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

    #for _ in read_json(fname, CACHE_DIR):
    #    pass


#                        db[refsnp_id]
#                        print(refsnp_id, assembly_name, position, orientation, file=sys.stderr)



                           # 486     7       126321918       0

                           #7245    22      42085844        0
                           #7245    22      42481848        0

                           #7245 GRCh38.p12 42085844
                           #7245 GRCh37.p13 42481848







#     for alleleinfo in info:
#         # has top level placement (ptlp) and assembly info
#         placement_annot = alleleinfo['placement_annot']
#         if alleleinfo['is_ptlp'] and \
#                 len(placement_annot['seq_id_traits_by_assembly']) > 0:
#             assembly_name = placement_annot[
#                 'seq_id_traits_by_assembly'][0]['assembly_name']
#
#             for a in alleleinfo['alleles']:
#                 spdi = a['allele']['spdi']
#                 if spdi['inserted_sequence'] != spdi['deleted_sequence']:
#                     (ref, alt, pos, seq_id) = (spdi['deleted_sequence'],
#                                                spdi['inserted_sequence'],
#                                                spdi['position'],
#                                                spdi['seq_id'])
#                     break
#             print("\t".join([assembly_name, seq_id, str(pos), ref, alt]))
#

# ALSO: https://www.ncbi.nlm.nih.gov/variation/notation/
#
# SPDI - NCBI Variation Notation for Variants with Known Breakpoints
#
# NCBI Variation Services use a new notation for variations described as Sequence Position Deletion Insertion or SPDI (Holmes
# et al., 2019). The notation represents an observed variant sequence using deleted and inserted sequences at a given position
# in a reference seqence.
#
# SPDI is a minor generalization of the traditional "ref" and "alt" notation. The "ref" corresponds to the deleted sequence
# and the "alt" corresponds to the inserted sequence. To clarify, using the term "deleted sequence" does not imply that someone
# is asserting that the mechanism behind the variant was a deletion then an insertion. It only specifies that the same variant
# sequence would be observed, if this deletion followed by this insertion was applied to the reference sequence.
#
# The SPDI notation uses four fields and is written out as four elements delimited by colons S:P:D:I, where S = SequenceId P =
# Position , a 0-based coordinate for where the Deleted Sequence starts D = DeletedSequence , sequence for the deletion, can
# be empty I = InsertedSequence , sequence for the insertion, can be empty The SPDI notation represents variation as deletion
# of a sequence (D) at a given position (P) in reference sequence (S) followed by insertion of a replacement sequence (I)
# at that same position. Position 0 indicates a deletion that starts immediately before the first nucleotide, and position
# 1 represents a deletion interval that starts between the first and second residues, and so on. Either the deleted or the
# inserted interval can be empty, resulting a pure insertion or deletion. The deleted and inserted sequences in SPDI are all
# written on the positive strand for two-stranded molecules.
#
#
# https://api.ncbi.nlm.nih.gov/variation/v0/#/RefSNP/get_beta_refsnp__rsid_
#
#   refsnp_id:
#   primary_snapshot_data:
#     placements_with_allele:
#       -
#
# placements_with_allele:
#
#     List of all placements, each containing a list of the alleles in the context of that reference region. Includes both
#     nucleotide and protein placements. For all placements, the list of alleles is the same length and in the same order. They
#     represent the alleles on the preferred top level placement (PTLP) in sorted order. So, on a given placement, the first allele
#     is how the first allele on the PTLP appears upon mapping to the given placement. Similarly for the second allele, and so on.
#
# placement_with_allele:
#
#     For nucleotide placements, each allele in this placement is stored as a SPDI. Each SPDI contains a reference sequence
#     identifier. For the set of alleles in SPDI syntax, they must all have the same reference sequence identifier, that matches
#     the seq_id attribute. For protein placements, the allele is either in SPDI syntax, or gives a general description of a frameshift.

# https://ftp.ncbi.nih.gov/snp/latest_release/JSON/rsjson_demo.py

# sequence_id_traits_by_assembly

# The relationships between this sequence and the genomic assemblies in which it participates (if any)


#     for placement in data["placements_with_allele"]:
#
#         position = placement["alleles"][0]["allele"]["spdi"]["position"]
#
#         if placement["placement_annot"]["is_aln_opposite_orientation"] == True:
#             orientation = "1"
#         else:
#             orientation = "0"
#
#         for assembly in placement["placement_annot"]["seq_id_traits_by_assembly"]:
#             assembly_name = assembly["assembly_name"]
#             db.setdefault(assembly_name, []).append((assembly_name, position, orientation))
#
#     print(db)
#


# {'alleles': [{'allele': {'spdi': {'deleted_sequence': 'C',
#                                   'inserted_sequence': 'C',
#                                   'position': 21013737,
#                                   'seq_id': 'NC_000022.11'}},
#               'hgvs': 'NC_000022.11:g.21013738='},
#              {'allele': {'spdi': {'deleted_sequence': 'C',
#                                   'inserted_sequence': 'T',
#                                   'position': 21013737,
#                                   'seq_id': 'NC_000022.11'}},
#               'hgvs': 'NC_000022.11:g.21013738C>T'}],
#  'is_ptlp': True,
#  'placement_annot': {'is_aln_opposite_orientation': False,
#                      'is_mismatch': False,
#                      'mol_type': 'genomic',
#                      'seq_id_traits_by_assembly': [{'assembly_accession': 'GCF_000001405.38',
#                                                     'assembly_name': 'GRCh38.p12',
#                                                     'is_alt': False,
#                                                     'is_chromosome': True,
#                                                     'is_patch': False,
#                                                     'is_top_level': True}],
#                      'seq_type': 'refseq_chromosome'},
#  'seq_id': 'NC_000022.11'}
# {'alleles': [{'allele': {'spdi': {'deleted_sequence': 'C',
#                                   'inserted_sequence': 'C',
#                                   'position': 21368026,
#                                   'seq_id': 'NC_000022.10'}},
#               'hgvs': 'NC_000022.10:g.21368027='},
#              {'allele': {'spdi': {'deleted_sequence': 'C',
#                                   'inserted_sequence': 'T',
#                                   'position': 21368026,
#                                   'seq_id': 'NC_000022.10'}},
#               'hgvs': 'NC_000022.10:g.21368027C>T'}],
#  'is_ptlp': False,
#  'placement_annot': {'is_aln_opposite_orientation': False,
#                      'is_mismatch': False,
#                      'mol_type': 'genomic',
#                      'seq_id_traits_by_assembly': [{'assembly_accession': 'GCF_000001405.25',
#                                                     'assembly_name': 'GRCh37.p13',
#                                                     'is_alt': False,
#                                                     'is_chromosome': True,
#                                                     'is_patch': False,
#                                                     'is_top_level': True}],
#                      'seq_type': 'refseq_chromosome'},
#  'seq_id': 'NC_000022.10'}



# {'seq_id': 'NC_000022.11', 'is_ptlp': True, 'placement_annot': {'seq_type': 'refseq_chromosome', 'mol_type': 'genomic', 'seq_id_traits_by_assembly': [{'assembly_name': 'GRCh38.p12', 'assembly_accession': 'GCF_000001405.38', 'is_top_level': True, 'is_alt': False, 'is_patch': False, 'is_chromosome': True}], 'is_aln_opposite_orientation': False, 'is_mismatch': False}, 'alleles': [{'allele': {'spdi': {'seq_id': 'NC_000022.11', 'position': 21013737, 'deleted_sequence': 'C', 'inserted_sequence': 'C'}}, 'hgvs': 'NC_000022.11:g.21013738='}, {'allele': {'spdi': {'seq_id': 'NC_000022.11', 'position': 21013737, 'deleted_sequence': 'C', 'inserted_sequence': 'T'}}, 'hgvs': 'NC_000022.11:g.21013738C>T'}]}

# {'seq_id': 'NC_000022.10', 'is_ptlp': False, 'placement_annot': {'seq_type': 'refseq_chromosome', 'mol_type': 'genomic', 'seq_id_traits_by_assembly': [{'assembly_name': 'GRCh37.p13', 'assembly_accession': 'GCF_000001405.25', 'is_top_level': True, 'is_alt': False, 'is_patch': False, 'is_chromosome': True}], 'is_aln_opposite_orientation': False, 'is_mismatch': False}, 'alleles': [{'allele': {'spdi': {'seq_id': 'NC_000022.10', 'position': 21368026, 'deleted_sequence': 'C', 'inserted_sequence': 'C'}}, 'hgvs': 'NC_000022.10:g.21368027='}, {'allele': {'spdi': {'seq_id': 'NC_000022.10', 'position': 21368026, 'deleted_sequence': 'C', 'inserted_sequence': 'T'}}, 'hgvs': 'NC_000022.10:g.21368027C>T'}]}




#for line in f2:
#    d = json.loads(line.decode('utf-8'))
#    snpid = d['refsnp_id']
#    orientation = '-'
#
#    if d['present_obs_movements']:
#        position = str(d['present_obs_movements'][0]['allele_in_cur_release']['position'])
#    else:
#        debug(f'rs{snpid} on chr{chromosome} does not have a position available')
#        continue
#
#    if len(d['primary_snapshot_data']['allele_annotations'][0]['assembly_annotation']) > 0:
#        if len(d['primary_snapshot_data']['allele_annotations'][0]['assembly_annotation'][0]['genes']) > 0:
#            orientation = d['primary_snapshot_data']['allele_annotations'][0]['assembly_annotation'][0]['genes'][0]['orientation']
#            if orientation == 'plus':
#                orientation = '0'
#            elif orientation == 'minus':
#                orientation = '1'
#            else:
#                orientation = '-'
#    else:
#        debug(f'rs{snpid} on chr{chromosome} does not have a orientation information', level=2)
#
#    print(snpid + " " + chromosome + " " + position + " " + orientation, file=out)
#
#debug(f'Finished parsing chr{chromosome} dbsnp file')



# # ===========================================================================
# #
# #                            PUBLIC DOMAIN NOTICE
# #               National Center for Biotechnology Information
# #
# #  This software/database is a "United States Government Work" under the
# #  terms of the United States Copyright Act.  It was written as part of
# #  the author's official duties as a United States Government employee and
# #  thus cannot be copyrighted.  This software/database is freely available
# #  to the public for use. The National Library of Medicine and the U.S.
# #  Government have not placed any restriction on its use or reproduction.
# #
# #  Although all reasonable efforts have been taken to ensure the accuracy
# #  and reliability of the software and data, the NLM and the U.S.
# #  Government do not and cannot warrant the performance or results that
# #  may be obtained by using this software or data. The NLM and the U.S.
# #  Government disclaim all warranties, express or implied, including
# #  warranties of performance, merchantability or fitness for any particular
# #  purpose.
# #
# #  Please cite the author in any work or product based on this material.
# #
# # ===========================================================================
# # Script name: rsjson_demo.py
# # Description: a demo script to parse dbSNP RS JSON object.  The script will
# # produce tab-delimited output containing tthe assembly version, sequence ID,
# # position, reference allele, variant allele and ClinVar clinical significance
# # if available.
# # Author:  Lon Phan  lonphan@ncbi.nlm.nih.gov
# # For help please contact: tkt-varhd@ncbi.nlm.nih.gov
# #
# #
# # ---------------------------------------------------------------------------
#
#
# import argparse
# import json
# import bz2
#
#
# def printAllele_annotations(primary_refsnp):
#     '''
#     rs clinical significance
#     '''
#     for annot in primary_refsnp['allele_annotations']:
#         for clininfo in annot['clinical']:
#             print(",".join(clininfo['clinical_significances']))
#
#
# def printPlacements(info):
#     '''
#     rs genomic positions
#     '''
#
#     for alleleinfo in info:
#         # has top level placement (ptlp) and assembly info
#         placement_annot = alleleinfo['placement_annot']
#         if alleleinfo['is_ptlp'] and \
#                 len(placement_annot['seq_id_traits_by_assembly']) > 0:
#             assembly_name = placement_annot[
#                 'seq_id_traits_by_assembly'][0]['assembly_name']
#
#             for a in alleleinfo['alleles']:
#                 spdi = a['allele']['spdi']
#                 if spdi['inserted_sequence'] != spdi['deleted_sequence']:
#                     (ref, alt, pos, seq_id) = (spdi['deleted_sequence'],
#                                                spdi['inserted_sequence'],
#                                                spdi['position'],
#                                                spdi['seq_id'])
#                     break
#             print("\t".join([assembly_name, seq_id, str(pos), ref, alt]))
#
#
# parser = argparse.ArgumentParser(description='Example of parsing '
#                                              'JSON RefSNP Data')
# parser.add_argument('-i', dest='input_fn', required=True,
#                     help='The name of the input file to parse')
#
# args = parser.parse_args()
#
#
# cnt = 0
# with bz2.BZ2File(args.input_fn, 'rb') as f_in:
#     for line in f_in:
#         rs_obj = json.loads(line.decode('utf-8'))
#         print(rs_obj['refsnp_id'] + "\t")  # rs ID
#
#         if 'primary_snapshot_data' in rs_obj:
#             primary_snapshot_data = rs_obj['primary_snapshot_data']
#             printPlacements(primary_snapshot_data['placements_with_allele'])
#             printAllele_annotations(primary_snapshot_data)
#             print("\n")
#
#         cnt += 1
#         if (cnt > 1000):
#             break
