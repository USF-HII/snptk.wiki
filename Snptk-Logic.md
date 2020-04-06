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

*****************************************                                                                                                                                                                        

## update-snpid-and-position (ncbi offset=1)                                                                                                                                                                         
   
```                                                                                                                                                                                                               
$ head tmp/snptk-update-snpid-and-position/*                                                                                                                                                                      
==> tmp/snptk-update-snpid-and-position/chr_update.txt <==                                                                                                                                                        
                                                                                                                                                                                                                  
==> tmp/snptk-update-snpid-and-position/coord_update.txt <==                                                                                                                                                      
rs13207673      25901134                                                                                                                                                                                          
rs9356991       25901759                                                                                                                                                                                          
rs6910174       25904415                                                                                                                                                                                          
rs3846838       25911776                                                                                                                                                                                          
rs6905887       25912104                                                                                                                                                                                          
rs3799369       25912635                                                                                                                                                                                          
rs6932113       25913099                                                                                                                                                                                          
rs6938233       25914078                                                                                                                                                                                          
rs2071299       25914802                                                                                                                                                                                          
rs2071298       25914902                                                                                                                                                                                          
                                                                                                                                                                                                                  
==> tmp/snptk-update-snpid-and-position/deleted_snps.txt <==                                                                                                                                                      
rs7761697                                                                                                                                                                                                         
6p0316                                                                                                                                                                                                            
SNP_A_30018337                                                                                                                                                                                                    
AA_A_-15_30018338                                                                                                                                                                                                 
AA_A_-11_30018350                                                                                                                                                                                                 
SNP_A_30018350                                                                                                                                                                                                    
SNP_A_30018357                                                                                                                                                                                                    
SNP_A_30018381                                                                                                                                                                                                    
SNP_A_30018398                                                                                                                                                                                                    
SNP_A_30018408                                                                                                                                                                                                    
                                                                                                                                                                                                                  
==> tmp/snptk-update-snpid-and-position/updated_snps.txt <==                                                                                                                                                      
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
$ wc -l !$                                                                                                                                                                                                        
wc -l tmp/snptk-update-snpid-and-position/*                                                                                                                                                                       
     0 tmp/snptk-update-snpid-and-position/chr_update.txt                                                                                                                                                         
  4624 tmp/snptk-update-snpid-and-position/coord_update.txt                                                                                                                                                       
  2070 tmp/snptk-update-snpid-and-position/deleted_snps.txt                                                                                                                                                       
   177 tmp/snptk-update-snpid-and-position/updated_snps.txt                                                                                                                                                       
  6871 total                                     
         
```                                                                                                                                                                                                         
******************************************                                                                                                                                                                        
                                                                                                                                                                                                  
## update-snpid-and-position (ncbi offset=0)                                                                                                                                                                         
      
```                                                                                                                                                                                                            
head tmp/snptk-update-snpid-and-position/*                                                                                                                                                                        
==> tmp/snptk-update-snpid-and-position/chr_update.txt <==                                                                                                                                                        
                                                                                                                                                                                                                  
==> tmp/snptk-update-snpid-and-position/coord_update.txt <==                                                                                                                                                      
rs12191629      2619                                                                                                                                                                                              
rs13203358      4736                                                                                                                                                                                              
rs6922256       5099                                                                                                                                                                                              
rs6925087       7011                                                                                                                                                                                              
rs4368798       7629                                                                                                                                                                                              
rs6915555       9425                                                                                                                                                                                              
rs3800302       11491                                                                                                                                                                                             
rs7768682       12576                                                                                                                                                                                             
rs12204145      14314                                                                                                                                                                                             
rs6931849       17575                                                                                                                                                                                             
                                                                                                                                                                                                                  
==> tmp/snptk-update-snpid-and-position/deleted_snps.txt <==                                                                                                                                                      
rs7761697                                                                                                                                                                                                         
6p0316                                                                                                                                                                                                            
SNP_A_30018337                                                                                                                                                                                                    
AA_A_-15_30018338                                                                                                                                                                                                 
AA_A_-11_30018350                                                                                                                                                                                                 
SNP_A_30018350                                                                                                                                                                                                    
SNP_A_30018357                                                                                                                                                                                                    
SNP_A_30018381                                                                                                                                                                                                    
SNP_A_30018398                                                                                                                                                                                                    
SNP_A_30018408                                                                                                                                                                                                    
                                                                                                                                                                                                                  
==> tmp/snptk-update-snpid-and-position/updated_snps.txt <==                                                                                                                                                      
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
$ !wc                                                                                                                                                                                                             
wc -l tmp/snptk-update-snpid-and-position/*                                                                                                                                                                       
     0 tmp/snptk-update-snpid-and-position/chr_update.txt                                                                                                                                                         
  3955 tmp/snptk-update-snpid-and-position/coord_update.txt                                                                                                                                                       
  2070 tmp/snptk-update-snpid-and-position/deleted_snps.txt                                                                                                                                                       
   177 tmp/snptk-update-snpid-and-position/updated_snps.txt                                                                                                                                                       
  6202 total                                  
```

Getting weird coordinate updates such as 

rs12191629      2619

This is due to GRCh37 having 2 of the same rs #'s inside of the VCF 
```
$ zgrep -w 12191629 tmp/work/dbsnp-GRCh37.gz.d/*                                              
tmp/work/dbsnp-GRCh37.gz.d/09:1227718696 5 12191629 -                                         
tmp/work/dbsnp-GRCh37.gz.d/11:1480465279 6 12191629 0                                         
tmp/work/dbsnp-GRCh37.gz.d/11:12191629 6 26588461 -                                           
tmp/work/dbsnp-GRCh37.gz.d/14:889673307 8 12191629 -                                          
tmp/work/dbsnp-GRCh37.gz.d/31:12191629 6 2619 -     
```

Inside of the original GRCh37 before mappings to chromosomes:
```
$ zgrep -w rs12191629 tmp/data/dbsnp-GRCh37.gz                                                                                                                                               
rs12191629 NC_000006.11 26588461               
rs12191629 NW_004070866.1 2619  
```

The way bin/snptk-map-grch37-chromosomes.py is set up, I assumed only one copy of rs #'s are present in dbsnp GRCh37. Might need to not include copies. 

******************************************                                                                                                                                                                        

After not including duplicate rs #'s in GRCh37 dbsnp we get the following results: 

```
head tmp/snptk-update-snpid-and-position/*
==> tmp/snptk-update-snpid-and-position/chr_update.txt <==

==> tmp/snptk-update-snpid-and-position/coord_update.txt <==
rs3051146       28627533
rs5875188       29248564
rs16718 29335111
rs3029487       29383615
rs1233420       29503323
rs3215532       29522118
rs1233389       29552483
rs362521        29556759
rs5875197       29574595
rs2267635       29592431

==> tmp/snptk-update-snpid-and-position/deleted_snps.txt <==
rs7761697
6p0316
SNP_A_30018337
AA_A_-15_30018338
AA_A_-11_30018350
SNP_A_30018350
SNP_A_30018357
SNP_A_30018381
SNP_A_30018398
SNP_A_30018408

==> tmp/snptk-update-snpid-and-position/updated_snps.txt <==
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


(base) jmoreno8@svc-3024-5-10.rc.usf.edu:~/dev/usf-hii/snptk (dev-morenoj * u=)
$ !wc -l
wc -l tmp/snptk-update-snpid-and-position/* -l
    0 tmp/snptk-update-snpid-and-position/chr_update.txt
  207 tmp/snptk-update-snpid-and-position/coord_update.txt
 2070 tmp/snptk-update-snpid-and-position/deleted_snps.txt
  177 tmp/snptk-update-snpid-and-position/updated_snps.txt
 2454 total


``` 