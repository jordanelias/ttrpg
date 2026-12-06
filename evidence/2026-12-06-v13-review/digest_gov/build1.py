import json
OUT=[]
def r(n,title,kind,sub,scale,premise,ners,grade,cites,sources,verified,status,owner,layer,fixform,fixtext,est,grounded,carrier,deps,sal,nj,notes,seeds=None,seasons=None,control=False,extra=None):
    o={"id":f"GOVERN-{n:03d}","cat":"GOVERN","title":title[:120],"kind":kind,"subsystem":sub,"scale":scale,"premise":premise,"ners":ners,
       "evidence":{"grade":grade,"cites":cites,"seeds":seeds,"seasons":seasons,"control":control},
       "sources":sources,"verified_by":verified,"status":status,"owner":owner,"layer":layer,
       "fix":{"form":fixform,"text":fixtext[:400],"est_lines":est,"grounded":grounded},
       "carrier":carrier,"dependencies":deps,"saliency":sal,"needs_jordan":nj,"notes":(notes or "")[:300]}
    if grade in ("GREP","CLAIM"): o["needs_verification"]=True
    if extra: o.update(extra)
    OUT.append(o)

W="workplans/valoria_master_workplan_"
B43_04=f"B43.04 ({W}v13_part3.md:53)"
B43_01=f"B43.01 ({W}v13_part3.md:76)"
B43_03=f"B43.03 ({W}v13_part3.md:113)"
B37_10=f"B37.10 ({W}v12_part32.md:255)"
B38_61=f"B38.61 ({W}v12_part41.md:250)"
B98_77=f"B98.77 ({W}v12_part44_cont2.md:188)"
B98_60=f"B98.60 ({W}v12_part44_cont.md:385)"
B98_28=f"B98.28 ({W}v12_part44_cont.md:61)"
B44_07=f"B44.07 ({W}v13_part4.md:210)"
B39_15=f"B39.15 ({W}v12_part42.md:520)"
B38_06=f"B38.06 ({W}v12_part40.md:275)"
B38_07=f"B38.07 ({W}v12_part40.md:304)"
B98_42=f"B98.42 ({W}v12_part44_cont.md:204)"
B99_01=f"B99.01 ({W}v12_part44_cont3.md:120)"
B28_03=f"B28.03 ({W}v12_part35.md:169)"
B32_05=f"B32.05 ({W}v12_part34.md:232)"
B32_07=f"B32.07 ({W}v12_part34.md:261)"
B25_05=f"B25.05 ({W}v12_part30_cont.md:157)"
B38_08=f"B38.08 ({W}v12_part40.md:343)"
B45_01=f"B45.01 ({W}v13_part5.md:46)"
B98_12=f"B98.12 ({W}v12_part44.md:377)"
B21s_02=f"B21s.02 ({W}v12_part35_cont.md:441)"
B24a_01=f"B24a.01 ({W}v12_part28_cont.md:336)"
B44_05=f"B44.05 ({W}v13_part4.md:226)"
B47_07=f"B47.07 ({W}v13_part1.md:140)"
B33_51=f"B33.51 ({W}v12_part38_cont.md:586)"
B23_04=f"B23.04 ({W}v12_part37.md:141)"
B38_57=f"B38.57 ({W}v12_part41.md:183)"
B38_62=f"B38.62 ({W}v12_part41.md:264)"
B32_14=f"B32.14 ({W}v12_part34.md:#)"
