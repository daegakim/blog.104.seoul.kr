import json,copy
base={"slug":"exosome-misev2023","site":"104.seoul.kr",
"cover":{"tag":"기초 · 엑소좀 품질","lines":["[[엑소좀 품질 기준]]","{{MISEV2023}}"],"sub":"국제세포외소포학회 권고 정리","badges":[{"value":"2024년 2월","label":"권고 발표"},{"value":"1,000명+","label":"연구자 의견 수렴"}],"characters":["doctor","folder","patient"]},
"source_line":"(출처: 국제세포외소포학회 MISEV2023 등)",
"footer":"출처: Welsh 외 MISEV2023(2024.2) · Witwer 외 MSC 소포 기준안(2019.4)\n치료 적합성은 담당 의료진이 판단합니다. 그림: FTH 자체 제작 일러스트",
"meta":{"creator":"FTH 에프티에이치 (104.seoul.kr)","rights":"© 2026 FTH 에프티에이치. 자체 제작 일러스트","source":"https://104.seoul.kr/kr/","keywords":["엑소좀 품질 기준","MISEV2023","세포외소포","국제세포외소포학회","FTH"],"title":"엑소좀 품질 기준은 무엇일까? 국제학회 MISEV2023 권고 정리","description":"국제세포외소포학회 MISEV2023이 정한 원료 세포·분리·특성 분석 보고 기준.",
"alt_cover":"엑소좀 품질 기준 대표 그림: 의사와 연구 자료 캐릭터가 국제세포외소포학회 MISEV2023 권고와 1,000명 넘는 연구자 의견 수렴을 소개하는 일러스트"},
"file_ko":"엑소좀-품질기준-MISEV"}
s1=copy.deepcopy(base); s1["info_title"]={"lines":["[[MISEV2023]]","{{한눈에 보기}}"]}; s1["summary"]="세포외소포 연구의 최소 보고 기준이에요"
s1["meta"]["alt_info"]="MISEV2023 엑소좀 품질 기준 한눈에 보기 그림: 2024년 2월 발표, 2014년과 2018년 판에 이은 세 번째 판, 1,000명 넘는 연구자 의견 수렴"
s1["sections"]=[{"type":"stats","title":"핵심 숫자","color":"sky","character":"folder","lead":"세 번째로 고친 국제 권고","items":[{"value":"2024년 2월","label":"MISEV2023 발표","note":"J Extracell Vesicles"},{"value":"3번째 판","label":"2014·2018 다음","note":"앞선 판도 대부분 유효"},{"value":"1,000명+","label":"연구자 의견","note":"전문 작업반과 함께"}]}]
s2=copy.deepcopy(base); s2["file_ko"]+="-2"; s2["info_title"]={"lines":["[[원료 세포]]","{{기록 순서}}"]}; s2["summary"]="똑같이 따라 할 수 있게 적어요"
s2["meta"]["alt_info"]="원료 세포 기록 순서 그림: 세포 종류와 생존율, 배양 조건과 첨가물 비율, 세포를 키우지 않은 배양액 비교, 분리 전후 보관 조건 기록"
s2["sections"]=[{"type":"steps","title":"배양액에서 소포 얻기","color":"mint","character":"doctor","items":[{"title":"세포 종류와 생존율","sub":"거둘 때 밀도도 함께"},{"title":"배양 조건과 첨가물","sub":"출처와 비율 기록"},{"title":"빈 배양액 비교","sub":"세포 없이 같은 처리"},{"title":"보관 조건 기록","sub":"분리 전후 모두"}]}]
s3=copy.deepcopy(base); s3["file_ko"]+="-3"; s3["info_title"]={"lines":["[[표지 단백질]]","{{세 범주}}"]}; s3["summary"]="범주마다 하나 이상 분석해요"
s3["meta"]["alt_info"]="표지 단백질 세 범주 그림: 1범주 막 단백질, 2범주 세포질 단백질, 3범주 알부민과 아포지단백 같은 불순물 성분, 범주마다 하나 이상 분석"
s3["sections"]=[{"type":"list","title":"MISEV2023 표지 단백질","color":"lemon","character":"folder","items":[{"head":"1범주","text":"막을 관통하거나 막에 붙은 단백질"},{"head":"2범주","text":"소포 안쪽 세포질 단백질"},{"head":"3범주","text":"알부민·아포지단백 같은 불순물"},{"head":"여러 방법","text":"측정 한계가 다른 방법 함께"}]}]
s4=copy.deepcopy(base); s4["file_ko"]+="-4"; s4["info_title"]={"lines":["[[줄기세포 소포]]","{{기준안}}"]}; s4["summary"]="2019년 4개 학회 제안이에요"
s4["meta"]["alt_info"]="줄기세포 유래 엑소좀 기준안 그림: 2019년 4개 학회 제안, CD73·CD90·CD105 있음, CD14·CD34·CD11b 없음, 기준 시료와 비교"
s4["sections"]=[{"type":"list","title":"중간엽 기질세포 소포","color":"lilac","character":"doctor","items":[{"head":"있어야 할 표지","text":"CD73 · CD90 · CD105"},{"head":"없어야 할 표지","text":"CD14 · CD34 · CD11b"},{"head":"수치로 확인","text":"지질 대 단백질 비율, 막 온전성"},{"head":"기준 시료","text":"특성을 밝혀 둔 시료와 비교"}]}]
for i,s in enumerate([s1,s2,s3,s4],1): json.dump(s,open(f'spec{"" if i==1 else i}.json','w'),ensure_ascii=False,indent=1)
