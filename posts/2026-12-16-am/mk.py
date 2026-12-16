import json,copy
base={"slug":"consent-helsinki","site":"104.seoul.kr",
"cover":{"tag":"국제 기준 · 설명 동의","lines":["[[줄기세포 치료]]","{{동의서 국제 기준}}"],"sub":"세계의사회 헬싱키 선언 핵심","badges":[{"value":"2024년","label":"헬싱키 선언 개정"},{"value":"37개","label":"선언 문단"}],"characters":["doctor","folder","patient"]},
"source_line":"(출처: 세계의사회·국제줄기세포학회 공식 자료)",
"footer":"출처: 세계의사회 헬싱키 선언(2024.10 개정) · 국제줄기세포학회 설명 동의 기준 1.0판(2019.8)\n치료 적합성은 담당 의료진이 판단합니다. 그림: FTH 자체 제작 일러스트",
"meta":{"creator":"FTH 에프티에이치 (104.seoul.kr)","rights":"© 2026 FTH 에프티에이치. 자체 제작 일러스트","source":"https://104.seoul.kr/kr/","keywords":["줄기세포 치료 동의서","헬싱키 선언","설명 동의","국제줄기세포학회","FTH"],"title":"줄기세포 치료 동의서, 헬싱키 선언이 정한 국제 기준은?","description":"헬싱키 선언 2024년 개정판이 정한 설명 동의 원칙과 국제줄기세포학회의 13개 항목.",
"alt_cover":"줄기세포 치료 동의서 대표 그림: 의사와 환자 캐릭터가 헬싱키 선언 2024년 개정, 37개 문단을 소개하는 일러스트"},
"file_ko":"줄기세포-동의서-국제기준"}
s1=copy.deepcopy(base); s1["info_title"]={"lines":["[[헬싱키 선언]]","{{알려야 할 내용}}"]}; s1["summary"]="제26문단의 내용을 묶었어요"
s1["meta"]["alt_info"]="헬싱키 선언 제26문단 그림: 설명 동의서에 담을 내용으로 연구 목적과 방법, 이익과 위험, 연구자 자격과 연구비 출처, 비밀 보호와 보상을 정리한 목록"
s1["sections"]=[{"type":"list","title":"동의서에 담을 내용","color":"sky","character":"folder","items":[{"head":"목적·방법","text":"무엇을 어떻게 하는지"},{"head":"이익·위험","text":"기대되는 점과 부담"},{"head":"자격·연구비","text":"연구자와 이해 충돌"},{"head":"비밀·보상","text":"정보 보호와 해를 입었을 때"}]}]
s2=copy.deepcopy(base); s2["file_ko"]+="-2"; s2["info_title"]={"lines":["[[설명 동의]]","{{동의 흐름}}"]}; s2["summary"]="이해한 뒤 자유롭게 정해요"
s2["meta"]["alt_info"]="헬싱키 선언의 동의 흐름 그림: 쉬운 말로 설명, 이해했는지 확인, 종이나 전자 문서로 동의 기록, 언제든 불이익 없이 철회"
s2["sections"]=[{"type":"steps","title":"설명에서 철회까지","color":"mint","character":"doctor","items":[{"title":"쉬운 말로 설명","sub":"사람마다 맞게 전달"},{"title":"이해 살피기","sub":"이해했는지 확인"},{"title":"동의 기록","sub":"종이나 전자 문서"},{"title":"언제든 철회","sub":"불이익 없이"}]}]
s3=copy.deepcopy(base); s3["file_ko"]+="-3"; s3["info_title"]={"lines":["[[임상시험 밖 시술]]","{{동의 기준}}"]}; s3["summary"]="국제줄기세포학회와 헬싱키 선언"
s3["meta"]["alt_info"]="임상시험 밖 줄기세포 시술의 동의 기준 그림: 국제줄기세포학회 2019년 8월 12일 1.0판, 알릴 내용 13개 항목, 헬싱키 선언 제37문단의 설명 동의"
s3["sections"]=[{"type":"stats","title":"핵심 숫자","color":"lemon","character":"folder","lead":"환자에게 알릴 내용을 정리한 기준","items":[{"value":"2019.8","label":"학회 1.0판","note":"8월 12일"},{"value":"13개","label":"학회 기준 항목","note":"승인 여부·비용 등"},{"value":"제37문단","label":"헬싱키 선언","note":"설명 동의 필요"}]}]
for i,s in enumerate([s1,s2,s3],1): json.dump(s,open(f'spec{"" if i==1 else i}.json','w'),ensure_ascii=False,indent=1)
