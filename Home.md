# Home

## Todo

- [ ] Finish <https://github.com/USF-HII/snptk/issues/11> (Finish NCBI dbSNP GRCh37 VCF has multiple entries)
  - We have multiple NC entries but running script to determine if its only for X and Y (may be PAR, Pseudo-Autosomal Region)
- [ ] Write bin/test-app for update-snpid-and-position
- [ ] (KC) Merge update-snpid-and-position and snpid-from-coord-update into new command update-from-map
  - Add option to provide plink command (`--plink-path`)
  - Add functionality to print command before running (e.g. "run> plink --bfile foo....")
  - Add `--dry-run` to not execute command
  - The two above will probably use a command function and take dry-run as a kwarg
- [ ] (LM) Update remove-duplicates
  - Add option to provide plink command (`--plink-path`)
  - Add option to provide bcftools command (`--bcftools-path`)
  - Add functionality to print command before running (e.g. "run> plink --bfile foo....")
  - Add `--dry-run` to not execute command
- New JSON format
  - [ ] Write document how we generate the flat file from NCBI source files with utility
        <https://github.com/USF-HII/snptk#preprocessing-of-ncbi-snp-data>
  - GRCh37 (Pending <https://github.com/USF-HII/snptk/issues/11>)
- [ ] Check backwards compatibility with new snptk code for less than b152 dbsnp

## Complete

- [x] Renamed update-snpid-and-position and snpid-from-coord (map-using-coord and map-using-rs-id)
- [x] Write bin/test-app for snpid-from-coord-update

## Notes

- Adding option map-using-rs-id: --keep-non-matching ??

1. Conversion of GRCh37 VCF to flat file
- generate duplicate PAR region snps file with mutiple entries   (File A)
- if there are dup;icates should all be written to flat file?
  duplicate w/ 2
   --> flat file
   --> logged

2. Log when snps cannot be updated due to multiple entries inside of dbsnp
- This implies that we will need to generate an addition file lalong side of dbSNP which will ONLY be for GRCH37 runs? (file A)

Check GRCh38 for multiple entries. Inside of GRCh38 only one rs# and position is reported

Bim:
rs123 (inside of duplicated log file A)

dbsnp:
  - no rs123

map-using-rs-id
  drop

  if snp in dbsnp
  if else snp in file A (--include-file=<filename>) # log: keeping snp due to presence in include file "<file>"

  else drop

map-using-rs-coord --skip-rs-id
  rs123

--assembly grch37/38







---


- Mapping Subcommands
  - map-using-coord
  - map-using-rs-id
- Update Subcommands
  - remove-duplicates
  - update-from-map
    (merge functionality of snpid-and-position-update/snpid-from-coord-update dynamically testing for map files)

- remove_duplicates uses bcftools because plink removes _all_ copies of the duplicates
