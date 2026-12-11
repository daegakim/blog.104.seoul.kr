import json,copy
base={"slug":"plan-change-discontinuation","site":"104.seoul.kr",
"cover":{"tag":"일본 제도 · 재생의료법","lines":["[[치료 계획]]","{{변경과 중지 절차}}"],"sub":"재생의료 제공기관이 밟는 법정 절차","badges":[{"value":"10일 안","label":"경미한 변경·중지 신고"},{"value":"90일","label":"1종 계획 변경 명령 기간"}],"characters":["doctor","folder","patient"]},
"source_line":"(출처: 일본 재생의료법·후생노동성 안내)",
"footer":"출처: 재생의료 등의 안전성 확보 등에 관한 법률(2013년 법률 제85호) · 후생노동성 재생의료 안내\n치료 적합성은 담당 의료진이 판단합니다. 그림: FTH 자체 제작 일러스트",
"meta":{"creator":"FTH 에프티에이치 (104.seoul.kr)","rights":"© 2026 FTH 에프티에이치. 자체 제작 일러스트","source":"https://104.seoul.kr/kr/stem-cell/other/japan-regulation/","keywords":["일본 재생의료 치료 계획 변경","재생의료 제공 중지","재생의료법","인정 재생의료 위원회","FTH"],"title":"일본 재생의료 치료 계획 변경과 중지, 제공기관은 어떤 절차를 밟나요?","description":"일본 재생의료법 제4·5·6·8·9·10조로 본 제공 계획 변경·경미한 변경·중지 절차와 1종 재생의료 규칙.",
"alt_cover":"일본 재생의료 치료 계획 변경과 중지 대표 그림: 의사와 서류 폴더 캐릭터가 바뀐 계획서를 위원회와 후생노동성에 제출하는 순서를 설명하는 일러스트"},
"file_ko":"재생의료-계획-변경"}
s1=copy.deepcopy(base); s1["info_title"]={"lines":["[[계획 변경]]","{{네 단계}}"]}; s1["summary"]="경미하지 않은 변경은 바꾸기 전에 제출해요"
s1["meta"]["alt_info"]="일본 재생의료 제공 계획 변경 절차 그림: 변경 내용 정리, 인정 재생의료 위원회 의견 듣기, 바뀐 계획을 후생노동대신에게 미리 제출, 1종은 정해진 기간이 지난 뒤 바뀐 내용으로 제공하는 순서"
s1["sections"]=[{"type":"steps","title":"변경 순서","color":"sky","character":"folder","items":[{"title":"변경 내용 정리","sub":"바뀌는 항목 확인"},{"title":"위원회 의견","sub":"인정 재생의료 위원회"},{"title":"바뀐 계획 제출","sub":"후생노동대신에게 미리"},{"title":"1종은 기간 뒤","sub":"바뀐 내용으로 제공"}]}]
s2=copy.deepcopy(base); s2["file_ko"]+="-2"; s2["info_title"]={"lines":["[[1종 재생의료]]","{{변경 규칙}}"]}; s2["summary"]="법 제7조·제8조·제9조·제10조"
s2["meta"]["alt_info"]="1종 재생의료 계획 변경 규칙 그림: 후생노동대신이 제출일부터 90일 안에 변경 명령 가능, 기간이 지나기 전에는 바뀐 내용으로 제공 불가, 바뀌기 전 계획대로의 치료는 계속 가능, 특정 인정 위원회 심사"
s2["sections"]=[{"type":"list","title":"1종 계획 변경","color":"mint","character":"doctor","items":[{"head":"90일","text":"제출일부터 이 기간 안에 변경 명령 가능"},{"head":"기간 전","text":"바뀐 내용으로는 제공하지 않음"},{"head":"계속 가능","text":"바뀌기 전 계획대로 하던 치료"},{"head":"심사 위원회","text":"특정 인정 재생의료 위원회"}]}]
s3=copy.deepcopy(base); s3["file_ko"]+="-3"; s3["info_title"]={"lines":["[[경미한 변경·중지]]","{{10일 안 신고}}"]}; s3["summary"]="위원회에 알리고 후생노동대신에게 신고"
s3["meta"]["alt_info"]="경미한 변경과 제공 중지 신고 그림: 경미한 변경은 변경한 날부터 10일 안, 제공 중지는 중지한 날부터 10일 안에 인정 위원회에 통지하고 후생노동대신에게 신고, 절차는 e-재생의료 사이트(2026년 12월 7일부터 운영 중지 공지)"
s3["sections"]=[{"type":"stats","title":"신고 기한","color":"lemon","character":"folder","lead":"법 제5조 제3항 · 제6조","items":[{"value":"10일","label":"경미한 변경","note":"변경한 날부터"},{"value":"10일","label":"제공 중지","note":"중지한 날부터"},{"value":"12.7","label":"e-재생의료 운영 중지 공지","note":"2026년, 최신 공지 확인"}]}]
for i,s in enumerate([s1,s2,s3],1): json.dump(s,open(f'spec{"" if i==1 else i}.json','w'),ensure_ascii=False,indent=1)
