# snptk

Helps analyze,translate SNP entries from NCBI dbSNP and others.

## Usage

    snptk <sub_command> [options...]

### map-using-coord

Updates the SNP ID column in a Plink [BIM](https://www.cog-genomics.org/plink2/formats#bim) formatted file using chromosome and position.

     usage: snptk map-using-coord [-h] [--bim-offset BIM_OFFSET] [-d DBSNP] [--keep-multi-snp-mappings]
                  [--keep-unmapped-rsids] [--skip-rs-ids] [-o OUTPUT_PREFIX]
                  bim

     positional arguments:
         bim

     optional arguments:
         -h, --help                           show this help message and exit
         --bim-offset BIM_OFFSET              used to indicate that bim file coordniates is off by 1
         -d DBSNP, --dbsnp DBSNP              path of NCBI Dbsnp i.e tmp/data/grch38p7/dbsnp.d/ 
         --keep-multi-snp-mappings            used to keep snps that have multi-snp-mappings i.e chr6 at position 123 maps to rs123 and rs456
         --keep-unmapped-rsids                used to keep rs #'s that begin with "rs" but do not map by chromosome and position
         --skip-rs-ids                        used to not update any snps that begin with "rs" 
         -o OUTPUT_PREFIX, --output-prefix    output directory 
    
This will generate 2 plink edit maps 

- `<output_prefix>/deleted_snps.txt`
- `<output_prefix>/updated_snps.txt`

These files are then used by plink against the original `bim` using `snptk update-from-map`

### map-using-rs-id

Updates rs ID, chromosome, and position of a PLINK [BIM](https://www.cog-genomics.org/plink2/formats#bim) formatted file using rs ID.

    usage: snptk map-using-rs-id [-h] [-d DBSNP] [-r RS_MERGE]
                             [--bim-offset BIM_OFFSET]
                             [--include-file INCLUDE_FILE] [-o OUTPUT_PREFIX]
                             bim

    positional arguments:
        bim

    optional arguments:
        -h, --help                           show this help message and exit
        -d DBSNP, --dbsnp DBSNP              path of NCBI Dbsnp i.e tmp/data/grch38p7/dbsnp.d/ 
        -r RS_MERGE, --rs-merge RS_MERGE     path to rsmerge file i.e tmp/data/rsmerge.d/
        --bim-offset BIM_OFFSET              used to indicate that bim file coordniates is off by 1 
        --include-file INCLUDE_FILE          ??? used to not delete snps that are not found in dbsnp but have variable chromosome and position mappings 
         i.e tmp/data/dbsnp_GRCh37_multi_entries.gz (how to produce file is shown below https://github.com/USF-HII/snptk#preprocessing-of-ncbi-snp-data)
        -o OUTPUT_PREFIX, --output-prefix    output_directory 

This will generate 4  plink edit files as:
- `<output_prefix>/deleted_snps.txt`
- `<output_prefix>/updated_snps.txt`
- `<output_prefix>/coord_update.txt`
- `<output_prefix>/chr_update.txt`

These files are then used by plink against the original `bim` using `snptk update-from-map`

### remove_duplicates

Tool to remove duplicate snps inside of plink binary files bim, bed, and fam. Unlike using plink --list-duplicate-vars and --exclude to get rid of all snps that are duplicated, this tool keeps one copy of duplicated snps and removes the rest. This allows retention of data without unnecessarily throwing them away.  

Input plink files: test.bim, test.fam, test.bed 

    usage: snptk remove-duplicates [-h] [--plink PLINK] [--bcftools BCFTOOLS]
                               [--dry-run] [--plink-prefix PLINK_PREFIX]
                               [-o OUTPUT_PREFIX]

    optional arguments:
        -h, --help            show this help message and exit
        --plink PLINK         Path to plink; assumes exe is in path otherwise
        --bcftools BCFTOOLS   Path to bcftools; assumes exe is in path otherwise
        --dry-run, -n         Prints edit commands to screen without running 
        --plink-prefix        <path>/test
        -o OUTPUT_PREFIX      output directory 


This will output your final plink files:

      {output_prefix}/test_no_dups_final.{bim,fam,bed}

### update-from-map 
Feature that takes outputs from `map-using-rs-id` or `map-using-coord` and runs PLINK update commands. The order of plink updates is as follows: remove deleted, update variant IDs, update coordinates, update chromosome 

     usage: snptk update-from-map [-h] [--dry-run] [--plink PLINK] --map-dir
                             MAP_DIR
                             input_prefix output_prefix

     positional arguments:
         input_prefix
         output_prefix

     optional arguments:
         -h, --help         show this help message and exit
         --dry-run, -n
         --plink PLINK
         --map-dir MAP_DIR
     
This will output: 

     <output_prefix>.{bim,bed,fam} 

## Preprocessing of NCBI SNP data

NCBI changed their dbsnp data format beginning with build 152. The new data format is in json formatting. Due to this, preprocessing is required to make dbsnp json files compatiable with snptk. NCBI dbsnp json files can be found here:
https://ftp.ncbi.nih.gov/snp/archive/

### Processing GRCh38 dbsnp JSON data

We have provided a script inside of bin called snptk-parse-json.py. GRCh38 json data can be found at https://ftp.ncbi.nih.gov/snp/archive/b153/JSON/

Usage of snptk-parse-json to process snp data: 

       python3 snptk-parse-json.py --method dbsnp --outfile refsnp-chr1 refsnp-chr1.json.bz2

Usage of snptk-parse-json to process rsmerge data:

       python3 snptk-parse-json.py --method rsmerge --outfile Rsmerge refsnp-merged.json.bz2

**Note:** Once all chromosomes have been processed, files need to be concatenated into one gzip file. This can be easily done with cat. 

       cat chr1.gz {chr2, chr3,... chrMT}.gz > dbsnp-GRCh38.gz

### Processing GRCh37 dbsnp VCF data

GRCh37 is a little different than GRCh38 as NCBI does not provide json formatted files. Instead a GRCh37 VCF file is provided and located at https://ftp.ncbi.nih.gov/snp/archive/b153/VCF/GCF_000001405.25.gz. To process this file, we have provided a script inside of bin called snptk-parse-dbsnp-vcf which requires [bcftools](http://samtools.github.io/bcftools/) and [plink](http://zzz.bwh.harvard.edu/plink/) to use. 

Usage of snptk-parse-dbsnp-vcf:

       snptk-parse-dbsnp-vcf <input_vcf> <output_file> 

Although snptk-parse-dbsnp-vcf uses bcftools to extract snp information, the output does not contain correct chromosome assignments. In order to fix this issue, we need to map snp IDs to GRCh38 to assign correct chromosome value. To do this, we have a provided a script inside of bin called snptk-map-grch37-chromosomes.py to use. 

Usage of snptk-map-grch37-chromosomes.py:

       python3 snptk-map-grch37-chromosomes.py --grch37_dbsnp grch37.gz --grch38_dbsnp grch38.gz --outfile <outfile>

This will produce 2 files:

     <outfile>.gz 
     <outfile>_multi_entries.gz 

`<outfile>_multi_entries.gz` contains snps that have multi entries inside of the VCF file. These snps have 2 or more valid chromosome and positions listed inside of the VCF and this file can be passed in as an argument in feature `snptk map-using-rs-id --include-file`

## Concurrency

Since the reference files `snptk` deals with are rather large in number of records we have included a split utility to read the original file and split it into chunks within a directory.

If the input file is a directory as opposed to a file, the utility will use `concurrent.futures.ProcessPoolExecutor()` to parse all of the files in the directory to increase speed. It will use as many processes as there are files in the directory - currently 32 is a good guideline (the most expected on any node).

The recommended directory structure for a split file is `<file_path>.d/01`, `<file_path>.d/02`, etc.

For example:

    snptk-split \
      /shares/hii/bioinfo/ref/ncbi/human_9606_b151_GRCh38p7/b151_SNPChrPosOnRef_108.bcp.gz \
      tmp/data/grch38p7/dbsnp.d/ \
      32


