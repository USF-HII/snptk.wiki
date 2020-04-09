************************************                                                                                                                                                                          
## snpid-from-coord (NCBI offset = 1)                                                                                                                                                                                     

```                                                                                                                                                                                                                  
$ head tmp/snptk-snpid-from-coord/*
==> tmp/snptk-snpid-from-coord/deleted_snps.txt <==
rs13207673
rs9356991
rs6910174
rs3846838
rs3799369
rs6932113
rs2071299
rs2071298
rs7450342
rs1540273

==> tmp/snptk-snpid-from-coord/multi_snp_mappings.txt <==
6:26056072      rs773327544, rs781177240
6:26102708      rs1169534044, rs1434519588
6:26124243      rs1182081858, rs1294441139
6:26199524      rs756868083, rs1224132845
6:26231443      rs140529416, rs951031034
6:26302573      rs6456711, rs35310879
6:26477779      rs113503501, rs1448255296
6:26521353      rs1170427172, rs1422623477
6:26600156      rs531411683, rs1401644461
6:26620312      rs993376151, rs1381036419

==> tmp/snptk-snpid-from-coord/updated_snps.txt <==
rs6905887       rs1372515705
rs6938233       rs935656024
rs7770139       rs1276188573
rs9295676       rs763598119
rs2328903       rs755934274
rs9358896       rs1429513504
rs7746105       rs1480317589
rs1436306       rs1250577223
rs199729        rs570477640
rs11758372      rs1019004945
(base) jmoreno8@svc-3024-5-10.rc.usf.edu:~/dev/usf-hii/snptk (master * u=)
$ wc -l !$
wc -l tmp/snptk-snpid-from-coord/*
  3735 tmp/snptk-snpid-from-coord/deleted_snps.txt
   716 tmp/snptk-snpid-from-coord/multi_snp_mappings.txt
  2907 tmp/snptk-snpid-from-coord/updated_snps.txt
  7358 total
```                                                                                                                                                      
                                                                                                                                                                                                                  
New JSON NCBI files positions are not offset by 1!                                                                                                                                                                
                                                                                                                                                                                                                                                                                                                                                                                                                                 
****************************************    
   
## snpid-from-coord (NCBI offset = 0)                                                                                                                                                                                                                                                                                                                                                        

```
$ head tmp/snptk-snpid-from-coord/*                                                                                                                                                                               
==> tmp/snptk-snpid-from-coord/deleted_snps.txt <==                                                                                                                                                               
rs5875188                                                                                                                                                                                                         
rs3029487                                                                                                                                                                                                         
rs3215532                                                                                                                                                                                                         
rs1233389                                                                                                                                                                                                         
rs362521                                                                                                                                                                                                          
rs5875197                                                                                                                                                                                                         
rs2267635                                                                                                                                                                                                         
rs3129029                                                                                                                                                                                                         
rs25628                                                                                                                                                                                                           
rs1611354                                                                                                                                                                                                         
                                                                                                                                                                                                                  
==> tmp/snptk-snpid-from-coord/multi_snp_mappings.txt <==                                                                                                                                                         
6:26052291      rs6922788, rs1561925552                                                                                                                                                                           
6:26056072      rs8384, rs745616571                                                                                                                                                                               
6:26107790      rs198845, rs1561950698                                                                                                                                                                            
6:26124243      rs198820, rs1561956010                                                                                                                                                                            
6:26132664      rs707901, rs386698217                                                                                                                                                                             
6:26477779      rs6456728, rs926786046                                                                                                                                                                            
6:26600156      rs12204145, rs1421705696                                                                                                                                                                          
6:27090404      rs7745603, rs1562019678                                                                                                                                                                           
6:27152245      rs858967, rs1561754051                                                                                                                                                                            
6:27155297      rs2753053, rs71532285, rs1554114309                                                                                                                                                               
                                                                                                                                                                                                                  
==> tmp/snptk-snpid-from-coord/updated_snps.txt <==                                                                                                                                                               
rs12182289      rs9461239                                                                                                                                                                                         
rs7452534       rs4476815                                                                                                                                                                                         
rs7382357       rs4712980                                                                                                                                                                                         
rs1051478       rs9104                                                                                                                                                                                            
rs7766761       rs2451746                                                                                                                                                                                         
rs12527326      rs2498395                                                                                                                                                                                         
rs1234164       rs1102558                                                                                                                                                                                         
rs1234159       rs1102563                                                                                                                                                                                         
rs1234158       rs1102564                                                                                                                                                                                         
rs1234157       rs1102565                                                                                                                                                                                         
(base) jmoreno8@svc-3024-5-10.rc.usf.edu:~/dev/usf-hii/snptk (master * u=)                                                                                                                                        
(base) jmoreno8@svc-3024-5-10.rc.usf.edu:~/dev/usf-hii/snptk (master * u=)                                                                                                                                        
$ wc -l tmp/snptk-snpid-from-coord/*                                                                                                                                                                              
  692 tmp/snptk-snpid-from-coord/deleted_snps.txt                                                                                                                                                                 
  762 tmp/snptk-snpid-from-coord/multi_snp_mappings.txt                                                                                                                                                           
 1756 tmp/snptk-snpid-from-coord/updated_snps.txt                                                                                                                                                                 
 3210 total                                                                                                                                                                                                       

```                                                                                                                                                                 
                                                                                                                                                                                                                  
dbsnp:                                                                                                                                                                                                            
tmp/work/dbsnp-GRCh37.gz.d/11:5875188 6 29248564 0                                                                                                                                                                
                                                                                                                                                                                                                  
bim:                                                                                                                                                                                                              
$ grep rs5875188 tmp/HM_CEU_REF/HM_CEU_REF_hg19.bim                                                                                                                                                               
6       rs5875188       0       29248565        A       G                                                                                                                                                         
                                                                                                                                                                                                                  
rs5875188 inside of dbsnp has position 29248564, but inside of bim has position 29248565                                                                                                                          
                                                                                                                                                                                                                  
Thus without the offset, rs5875188 will be deleted                                                                                                                                                                
                                                                                                                                                                                                                  
                                                                                                                                                                                                                  
******************************************                                                                                                                                                                        
## snpid-from-coord reports no change updates (offset=0):                                                                                                                                                            
                                                                                                                                                                                                                  
updated_snps.txt:                                                                                                                                                                                                 
rs6922788       rs6922788                                                                                                                                                                                         
rs8384  rs8384                                                                                                                                                                                                    
rs198845        rs198845                                                                                                                                                                                          
rs198820        rs198820                                                                                                                                                                                                                                            
            
This issue was fixed by https://github.com/USF-HII/snptk/blob/dev-morenoj/snptk/app.py#L89-L93

******************************************                                                                                                                                                                        

The issue with trying to fix this module is the the discrepancy between dbsnp JSON and our own bim. We have concluded that NCBI JSON files use the lower coordinate bound of snps while our bim coornidates can vary from lower to upper bound. For example: 
```

Looking at rs5875188

JSON dbsnp:                                                                                                                                                                                                            
tmp/work/dbsnp-GRCh37.gz.d/11:5875188 6 29248564 0

Online dbsnp: 
NC_000006.11:g.29248564_29248565insT

Our bim: 
$ grep rs5875188 tmp/HM_CEU_REF/HM_CEU_REF_hg19.bim                                                                                                                                                               
6       rs5875188       0       29248565        A       G
```

Therefore going with the lower bound reported in NCBI JSON files is what I believe we should go with. 

******************************************                                                                                                                                                                        

There is also issues as we see that rs5875188 is included in deleted_snps.txt even though this is a valid snp but the coordinate is off by 1. To deal with this, I have included an argument `--keep-unmapped-rsids` that will not delete rs #'s that start with `rs`. There is not much we can do for snps that do not match to chr:position since these snps do not have a way to be identified for example snp `SNP_A_30018447` inside of HM_CEU_REF.bim. 

If the argument `--keep-unmapped-rsids` is given, the idea is that those rs #'s will be updated to their correct position using update-snpid-and-position module. 

******************************************                                                                                                                                                                        

Do nothing with snps that start with `rs` only update ambiguous snps such as SNP_HLA_5, exome1234, etc. Add feature to `keep-all-rsids`. This will insure that no snps are updated incorrectly because of multiple base pairs by position. Make an issue of this!