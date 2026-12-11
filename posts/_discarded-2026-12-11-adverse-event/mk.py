import json,copy
base={"slug":"adverse-event-reporting","site":"104.seoul.kr",
"cover":{"tag":"제도 · 안전 관리","lines":["[[이상 반응 보고]]","{{일본 PMDA·미국 FDA}}"],"sub":"세포치료 뒤 생긴 변화를 알리는 공식 창구","badges":[{"value":"15일","label":"FDA 세포·조직 시설 의무 보고"},{"value":"1980년","label":"일본 피해 구제 제도 시작"}],"characters":["doctor","folder","patient"]},
"source_line":"(출처: 미국 FDA·일본 PMDA 공식 자료)",
"footer":"출처: FDA MedWatch · FDA HCT/P Adverse Reaction Reporting · PMDA Profile of Services · PMDA 재생의료 제품 안전 정보\n치료 적합성은 담당 의료진이 판단합니다. 그림: FTH 자체 제작 일러스트",
"meta":{"creator":"FTH 에프티에이치 (104.seoul.kr)","rights":"© 2026 FTH 에프티에이치. 자체 제작 일러스트","source":"https://104.seoul.kr/kr/","keywords":["세포치료 이상 반응 보고","MedWatch","PMDA","피해 구제 제도","FTH"],"title":"세포치료 이상 반응 보고, 일본과 미국은 어디에 알리나요?","description":"미국 FDA MedWatch와 세포·조직 제품 보고 기준, 일본 PMDA 안전 정보와 피해 구제 제도를 공식 자료로 정리.",
"alt_cover":"세포치료 이상 반응 보고 제도 대표 그림: 의사와 서류 폴더 캐릭터가 환자의 보고서를 일본 PMDA와 미국 FDA 창구로 전달하는 경로를 설명하는 일러스트"},
"file_ko":"이상-반응-보고"}
s1=copy.deepcopy(base); s1["info_title"]={"lines":["[[보고가 모이는 길]]","{{환자·의료진·시설}}"]}; s1["summary"]="모인 보고는 안전 정보를 고치는 자료가 돼요"
s1["meta"]["alt_info"]="세포치료 이상 반응 보고 흐름 그림: 환자와 가족, 의료진, 제조·시설이 FDA MedWatch와 일본 PMDA에 보고하고, 모인 정보가 안전 정보 개정으로 이어지는 순서"
s1["sections"]=[{"type":"steps","title":"보고 흐름","color":"sky","character":"patient","items":[{"title":"환자·가족","sub":"담당 의사에게 먼저 알리기"},{"title":"의료진·시설","sub":"규제 기관에 보고"},{"title":"FDA·PMDA","sub":"모아서 안전 감시"},{"title":"안전 정보 개정","sub":"주의 사항 개선"}]}]
s2=copy.deepcopy(base); s2["file_ko"]+="-2"; s2["info_title"]={"lines":["[[미국 FDA]]","{{세포·조직 제품 보고}}"]}; s2["summary"]="2004년 11월 24일 확정 · 2005년 5월 25일 시행"
s2["meta"]["alt_info"]="미국 FDA 세포·조직 제품 보고 기준 그림: 2004년 11월 24일 규정 확정, 2005년 5월 25일 시행, 사망·생명 위협 등 감염 관련 중대 이상 반응 15일 안 Form FDA 3500A 보고, 환자는 MedWatch 자율 보고"
s2["sections"]=[{"type":"stats","title":"보고 기준","color":"mint","character":"folder","lead":"21 CFR 1271.350(a)","items":[{"value":"15일","label":"시설 의무 보고 기한","note":"Form FDA 3500A"},{"value":"자율","label":"환자·소비자 보고","note":"MedWatch · 3500B"},{"value":"중대","label":"감염 관련 반응","note":"사망·생명 위협·영구 손상·입원"}]}]
s3=copy.deepcopy(base); s3["file_ko"]+="-3"; s3["info_title"]={"lines":["[[일본 PMDA]]","{{피해 구제 제도}}"]}; s3["summary"]="승인된 재생의료 제품을 올바르게 썼을 때도 대상"
s3["meta"]["alt_info"]="일본 PMDA 피해 구제 제도 그림: 1980년 의약품 부작용 피해 구제 제도, 승인된 재생의료 제품 포함, 입원이 필요한 질병·생활을 크게 제한하는 장애·사망이 대상, 2004년 생물 유래 제품 감염 피해 구제"
s3["sections"]=[{"type":"list","title":"구제 제도 핵심","color":"lemon","character":"doctor","items":[{"head":"1980년","text":"의약품 부작용 피해 구제 제도 시작"},{"head":"대상 제품","text":"처방약·일반의약품·재생의료 제품"},{"head":"대상 피해","text":"입원이 필요한 질병·큰 장애·사망"},{"head":"2004년","text":"생물 유래 제품 감염 피해 구제"}]}]
for i,s in enumerate([s1,s2,s3],1): json.dump(s,open(f'spec{"" if i==1 else i}.json','w'),ensure_ascii=False,indent=1)
