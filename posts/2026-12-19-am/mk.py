import json,copy
base={"slug":"fact-jacie","site":"104.seoul.kr",
"cover":{"tag":"기초 · 기관 인증","lines":["[[세포치료 기관 인증]]","{{FACT · JACIE}}"],"sub":"국제 인증 기준과 확인 방법","badges":[{"value":"3년","label":"FACT 인증 유효"},{"value":"9판","label":"2025년 10월 개정"}],"characters":["doctor","folder","patient"]},
"source_line":"(출처: FACT 공식 안내, EBMT 발표 등)",
"footer":"출처: FACT 자주 묻는 질문·표준 안내 · EBMT 발표(2025.11) · Snowden 외(2017)\n치료 적합성은 담당 의료진이 판단합니다. 그림: FTH 자체 제작 일러스트",
"meta":{"creator":"FTH 에프티에이치 (104.seoul.kr)","rights":"© 2026 FTH 에프티에이치. 자체 제작 일러스트","source":"https://104.seoul.kr/kr/","keywords":["세포치료 기관 인증","FACT","JACIE","FACT-JACIE 국제 기준","FTH"],"title":"세포치료 기관 인증 FACT·JACIE란? 국제 기준과 확인 방법","description":"세포치료 국제 인증 FACT·JACIE의 기준 분야, 인증 절차, 2025년 개정, 확인 방법 정리.",
"alt_cover":"세포치료 기관 인증 대표 그림: 의사와 자료 캐릭터가 FACT·JACIE 국제 인증, FACT 인증 유효 기간 3년과 2025년 10월 9판 개정을 소개하는 일러스트"},
"file_ko":"세포치료-기관인증-FACT-JACIE"}
s1=copy.deepcopy(base); s1["info_title"]={"lines":["[[FACT · JACIE]]","{{한눈에 보기}}"]}; s1["summary"]="세포치료 기관의 국제 인증이에요"
s1["meta"]["alt_info"]="FACT·JACIE 한눈에 보기 그림: FACT 인증 유효 기간 3년, 두 번째 해 무렵 갱신 시작, 인증 절차는 대개 1년 이내"
s1["sections"]=[{"type":"stats","title":"핵심 숫자","color":"sky","character":"folder","lead":"FACT 공식 안내 기준","items":[{"value":"3년","label":"인증 유효 기간","note":"FACT 자주 묻는 질문"},{"value":"2년 무렵","label":"갱신 절차 시작","note":"만료 전에 마침"},{"value":"1년 이내","label":"인증에 걸리는 기간","note":"기관 준비에 따라"}]}]
s2=copy.deepcopy(base); s2["file_ko"]+="-2"; s2["info_title"]={"lines":["[[인증 기준]]","{{세 분야}}"]}; s2["summary"]="치료부터 실험실까지 살펴요"
s2["meta"]["alt_info"]="FACT·JACIE 인증 기준 세 분야 그림: 이식 기간 환자 진료와 시설, 기증자 돌봄과 세포 채취, 세포 처리·보관·전달 실험실, 기준 이행의 바탕인 품질 관리 체계"
s2["sections"]=[{"type":"list","title":"심사하는 세 분야","color":"mint","character":"doctor","items":[{"head":"임상 프로그램","text":"이식 기간 환자 진료와 시설"},{"head":"채취","text":"혈액·골수 세포를 모을 때 기증자 돌봄"},{"head":"처리","text":"세포 처리·보관·전달 실험실"},{"head":"품질 관리","text":"기준을 지키는 바탕이 되는 체계"}]}]
s3=copy.deepcopy(base); s3["file_ko"]+="-3"; s3["info_title"]={"lines":["[[인증 절차]]","{{네 단계}}"]}; s3["summary"]="서류와 현장 실사로 확인해요"
s3["meta"]["alt_info"]="FACT 인증 절차 네 단계 그림: 자격 신청서 제출, 실사 전 서류 제출, 현장 실사, 지적 사항이 있으면 기관이 보완"
s3["sections"]=[{"type":"steps","title":"FACT 인증 받는 순서","color":"lemon","character":"folder","items":[{"title":"자격 신청서","sub":"적용 기준 확인 뒤 제출"},{"title":"실사 전 서류","sub":"온라인으로 제출"},{"title":"현장 실사","sub":"실사원 현장 방문"},{"title":"지적 사항 보완","sub":"기관이 고쳐 반영"}]}]
s4=copy.deepcopy(base); s4["file_ko"]+="-4"; s4["info_title"]={"lines":["[[2025년 개정]]","{{9판 · 3판}}"]}; s4["summary"]="3년 동안 고쳐 쓴 기준이에요"
s4["meta"]["alt_info"]="FACT·JACIE 2025년 개정 그림: 2025년 10월 29일 조혈세포치료 9판과 면역 효과 세포 3판 발표, 3년 작업, 1,000건 넘는 공개 의견 검토"
s4["sections"]=[{"type":"stats","title":"2025년 개정판","color":"lilac","character":"doctor","lead":"EBMT 발표(2025년 11월)","items":[{"value":"10월 29일","label":"2025년 발표","note":"조혈세포 9판·면역세포 3판"},{"value":"3년","label":"개정 작업 기간","note":"여러 분야 함께"},{"value":"1,000건+","label":"공개 의견 검토","note":"결정 이유도 공개 예정"}]}]
for i,s in enumerate([s1,s2,s3,s4],1): json.dump(s,open(f'spec{"" if i==1 else i}.json','w'),ensure_ascii=False,indent=1)
