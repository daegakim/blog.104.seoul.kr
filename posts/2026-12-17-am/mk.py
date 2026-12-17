import json,copy
base={"slug":"frozen-fresh-cells","site":"104.seoul.kr",
"cover":{"tag":"기초 · 세포 품질 관리","lines":["[[동결 세포와 신선 세포]]","{{무엇이 다를까}}"],"sub":"해동·운송 품질 관리","badges":[{"value":"영하 135도","label":"동결 보관 예"},{"value":"36시간","label":"신선 제품 유효 기간 예"}],"characters":["doctor","folder","patient"]},
"source_line":"(출처: 미국 FDA·유럽 EMA 제품 설명서)",
"footer":"출처: 미국 FDA 라이온실 처방 정보(2024.12 승인) · 유럽 EMA 홀로클라 제품 정보(2015.2 허가)\n치료 적합성은 담당 의료진이 판단합니다. 그림: FTH 자체 제작 일러스트",
"meta":{"creator":"FTH 에프티에이치 (104.seoul.kr)","rights":"© 2026 FTH 에프티에이치. 자체 제작 일러스트","source":"https://104.seoul.kr/kr/","keywords":["동결 보존 세포","신선 세포","세포 해동","세포 운송","FTH"],"title":"동결 보존 세포와 신선 세포 차이, 해동·운송은 어떻게 관리할까?","description":"라이온실(동결)과 홀로클라(신선) 설명서로 본 보관 온도·해동·운송 시간 기준.",
"alt_cover":"동결 보존 세포와 신선 세포 차이 대표 그림: 의사와 환자 캐릭터가 영하 135도 이하 동결 보관과 상온 36시간 신선 운송을 소개하는 일러스트"},
"file_ko":"동결세포-신선세포-차이"}
s1=copy.deepcopy(base); s1["info_title"]={"lines":["[[동결 vs 신선]]","{{한눈에 비교}}"]}; s1["summary"]="승인 제품 설명서 두 가지로 봐요"
s1["meta"]["alt_info"]="동결 보존 세포와 신선 세포 비교 그림: 동결은 영하 135도 이하 보관과 해동 뒤 5시간, 신선은 15도에서 25도 운송과 유효 기간 36시간"
s1["sections"]=[{"type":"stats","title":"핵심 숫자","color":"sky","character":"folder","lead":"온도와 시간이 품질 관리의 중심","items":[{"value":"영하 135도","label":"동결 보관","note":"라이온실"},{"value":"5시간","label":"해동 뒤 투여","note":"첫 병 해동 시작부터"},{"value":"36시간","label":"신선 유효 기간","note":"홀로클라 15도에서 25도"}]}]
s2=copy.deepcopy(base); s2["file_ko"]+="-2"; s2["info_title"]={"lines":["[[동결 세포]]","{{해동 순서}}"]}; s2["summary"]="라이온실 처방 정보 기준이에요"
s2["meta"]["alt_info"]="동결 세포 제품 해동 순서 그림: 37도 물 30분 전 준비, 병마다 밀폐 주머니, 5분에서 8분 해동, 해동 시작 뒤 5시간 안에 투여"
s2["sections"]=[{"type":"steps","title":"녹여서 쓰기까지","color":"mint","character":"doctor","items":[{"title":"37도 물 준비","sub":"30분 전부터"},{"title":"병마다 밀폐 주머니","sub":"한 번에 4병까지"},{"title":"5분에서 8분 해동","sub":"얼음 다 녹기 전 꺼냄"},{"title":"5시간 안에 투여","sub":"첫 병 해동 시작부터"}]}]
s3=copy.deepcopy(base); s3["file_ko"]+="-3"; s3["info_title"]={"lines":["[[신선 세포]]","{{운송 관리}}"]}; s3["summary"]="홀로클라 제품 정보 기준이에요"
s3["meta"]["alt_info"]="신선 세포 제품 운송 관리 그림: 15도에서 25도 보관, 온도 기록계 단열 상자, 유효 기간 36시간, 용기 개봉 뒤 15분 안에 사용"
s3["sections"]=[{"type":"list","title":"운송과 사용 규칙","color":"lemon","character":"folder","items":[{"head":"15도에서 25도","text":"냉장·냉동하지 않음"},{"head":"단열 상자","text":"온도 기록계로 확인"},{"head":"36시간","text":"정해진 유효 기간"},{"head":"개봉 뒤 15분","text":"그 안에 사용"}]}]
for i,s in enumerate([s1,s2,s3],1): json.dump(s,open(f'spec{"" if i==1 else i}.json','w'),ensure_ascii=False,indent=1)
