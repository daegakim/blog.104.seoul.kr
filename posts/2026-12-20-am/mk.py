import json,copy
base={"slug":"dsmb","site":"104.seoul.kr",
"cover":{"tag":"기초 · 임상시험","lines":["[[데이터 안전성]]","{{모니터링 위원회}}"],"sub":"DSMB가 임상시험에서 하는 일","badges":[{"value":"1998년","label":"미국 NIH 정책"},{"value":"2024년","label":"FDA 지침 개정안"}],"characters":["doctor","folder","patient"]},
"source_line":"(출처: 미국 FDA·NIH, 유럽 EMA 공개 지침)",
"footer":"출처: FDA 지침 개정안(2024.2) · EMA 지침(2005, 2006 시행) · NIH 정책(1998)\n치료 적합성은 담당 의료진이 판단합니다. 그림: FTH 자체 제작 일러스트",
"meta":{"creator":"FTH 에프티에이치 (104.seoul.kr)","rights":"© 2026 FTH 에프티에이치. 자체 제작 일러스트","source":"https://104.seoul.kr/kr/","keywords":["데이터 안전성 모니터링 위원회","DSMB","DMC","세포치료 임상시험","FTH"],"title":"데이터 안전성 모니터링 위원회(DSMB)란? 세포치료 임상시험 속 역할","description":"임상시험 데이터 안전성 모니터링 위원회(DSMB)의 역할, 구성, 필요한 경우, 확인 방법 정리.",
"alt_cover":"데이터 안전성 모니터링 위원회 대표 그림: 의사와 자료 캐릭터가 DSMB를 소개하고, 1998년 미국 NIH 정책과 2024년 FDA 지침 개정안을 표시한 일러스트"},
"file_ko":"데이터안전성모니터링위원회-DSMB"}
s1=copy.deepcopy(base); s1["info_title"]={"lines":["[[DSMB]]","{{한눈에 보기}}"]}; s1["summary"]="임상시험을 중간에 살피는 독립 위원회예요"
s1["meta"]["alt_info"]="DSMB 한눈에 보기 그림: 모이는 자료를 정기적으로 검토, 의뢰자에게 계속·수정·중단을 권고, 의뢰자와 시험 진행에서 독립"
s1["sections"]=[{"type":"list","title":"DSMB가 하는 일","color":"sky","character":"folder","items":[{"head":"정기 검토","text":"시험 중 모이는 안전성·효과 자료"},{"head":"권고","text":"계속·수정·중단을 의뢰자에게"},{"head":"독립","text":"의뢰자와 시험 진행에서 떨어져"}]}]
s2=copy.deepcopy(base); s2["file_ko"]+="-2"; s2["info_title"]={"lines":["[[위원 구성]]","{{세 분야 전문가}}"]}; s2["summary"]="여러 분야가 함께 살펴요"
s2["meta"]["alt_info"]="DSMB 위원 구성 그림: 해당 질환 임상 의사, 생물통계 전문가, 필요하면 윤리 전문가, 의뢰자 직원과 시험 담당 연구자는 위원이 되지 않음"
s2["sections"]=[{"type":"list","title":"누가 위원이 되나요","color":"mint","character":"doctor","items":[{"head":"임상 의사","text":"해당 질환 진료 전문가"},{"head":"생물통계 전문가","text":"중간 분석 방법을 아는 사람"},{"head":"윤리 전문가","text":"필요하면 함께 참여"},{"head":"제외","text":"의뢰자 직원·시험 담당 연구자"}]}]
s3=copy.deepcopy(base); s3["file_ko"]+="-3"; s3["info_title"]={"lines":["[[언제 두나요]]","{{네 가지 경우}}"]}; s3["summary"]="모든 시험에 두는 것은 아니에요"
s3["meta"]["alt_info"]="DSMB를 두는 경우 그림: 생명을 위협하는 질환, 장기간 시험, 어린이 등 취약한 참가자, 중간 분석이나 설계 변경이 계획된 시험"
s3["sections"]=[{"type":"steps","title":"DSMB를 두는 경우","color":"lemon","character":"folder","items":[{"title":"중한 질환","sub":"생명을 위협하는 질환"},{"title":"긴 시험","sub":"오래 추적하는 시험"},{"title":"취약한 참가자","sub":"어린이 등"},{"title":"중간 분석","sub":"조기 중단·설계 변경 계획"}]}]
s4=copy.deepcopy(base); s4["file_ko"]+="-4"; s4["info_title"]={"lines":["[[규제 기관 문서]]","{{세 곳}}"]}; s4["summary"]="미국과 유럽이 기준을 정했어요"
s4["meta"]["alt_info"]="DSMB 관련 규제 문서 그림: 1998년 6월 10일 미국 NIH 정책, 2006년 1월 1일 시행 유럽 EMA 지침, 2024년 2월 미국 FDA 지침 개정안"
s4["sections"]=[{"type":"stats","title":"기준을 정한 문서","color":"lilac","character":"doctor","lead":"공개 원문 기준","items":[{"value":"1998년","label":"미국 NIH 정책","note":"6월 10일 발표"},{"value":"2006년","label":"유럽 EMA 지침","note":"1월 1일 시행"},{"value":"2024년","label":"미국 FDA 개정안","note":"2월 공개, 의견 수렴용"}]}]
for i,s in enumerate([s1,s2,s3,s4],1): json.dump(s,open(f'spec{"" if i==1 else i}.json','w'),ensure_ascii=False,indent=1)
