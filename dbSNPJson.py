#!/usr/bin/env python3

import bz2
import gzip
import json
import os
import pprint
import sys

import pickle

def error(msg):
    print(f"ERROR: {msg}", file=sys.stderr)


def analyze(fname, cache_dir):
    db = {}

    for rs_obj in read_json(fname, cache_dir):

        refsnp_id = rs_obj["refsnp_id"]

        for placement in rs_obj["primary_snapshot_data"]["placements_with_allele"]:

            annot = placement["placement_annot"]

            is_ptlp = placement["is_ptlp"]

            is_aln_opposite_orientation = annot["is_aln_opposite_orientation"]
            is_mismatch = annot["is_mismatch"]
            mol_type = annot["mol_type"]

            if len(annot["seq_id_traits_by_assembly"]) > 0:
                position = placement['alleles'][0]['allele']['spdi']['position']

                for trait in annot["seq_id_traits_by_assembly"]:

                    assembly_name = trait["assembly_name"]

                    #if trait['is_top_level'] and trait['is_chromosome']:

                    key = (assembly_name.replace("GRCh", ""), is_ptlp, is_aln_opposite_orientation, is_mismatch, mol_type, trait["is_alt"], trait["is_chromosome"], trait["is_patch"], trait["is_top_level"])

                    db.setdefault(key, set()).add(refsnp_id)

    fields = ["idx", "count", "name", "ptlp", "opp", "mism", "mol", "alt", "chrom", "patch", "top", "rsids"]

    print("".join("{0: <8}".format(str(x)) for x in fields))


    for n, k in enumerate(sorted(db, key=lambda x: len(db[x]), reverse=True), start=1):
        vals = [n, len(db[k])] + [x for x in k] + [",".join(sorted(list(db[k]), key=int)[:3])]
        print("".join("{0: <8}".format(str(x)) for x in vals))


def read_json(fname, cache_dir):
    cache_fname = os.path.join(cache_dir, os.path.basename(fname))

    if os.path.exists(cache_fname):
        print(f"Reading {cache_fname}", file=sys.stderr)

        with gzip.open(cache_fname, "rt", encoding="utf-8") as f:
            for line in f:
                yield json.loads(line)
    else:
        print(f"Writing {cache_fname}", file=sys.stderr)

        with bz2.open(fname, "rt", encoding="utf-8") as f_in, gzip.open(cache_fname, "w") as f_out:
            for line in f_in:
                rs_obj = json.loads(line)

                stripped_obj = {
                    "refsnp_id": rs_obj["refsnp_id"],
                    "primary_snapshot_data": {
                        "placements_with_allele":
                            rs_obj["primary_snapshot_data"]["placements_with_allele"]}
                    }

                f_out.write((json.dumps(stripped_obj) + "\n").encode("utf-8"))

                yield stripped_obj


def analyze_db():
    with open("tmp/parse-json.pickle", "rb") as f:
        db = pickle.load(f)

    for refsnp_id in db:
        for assembly in db[refsnp_id]:
            for entry in db[refsnp_id][assembly]:
                print(refsnp_id, assembly, entry)


if __name__ == "__main__":
    CACHE_DIR = "tmp/.cache"

    if not os.path.isdir(CACHE_DIR):
        os.makedirs(CACHE_DIR)

    fname = sys.argv[1]

    analyze(fname, CACHE_DIR)
