import json,copy
base={"slug":"cell-therapy-ltfu","site":"104.seoul.kr",
"cover":{"tag":"해외 제도 · 세포치료","lines":["[[세포치료제]]","{{장기 추적 관찰}}"],"sub":"해외 규제 기관이 정한 기간","badges":[{"value":"15년","label":"유전자 삽입 세포 추적"},{"value":"30년+","label":"유럽 자료 보관"}],"characters":["doctor","folder","patient"]},
"source_line":"(출처: 미국 FDA·유럽연합 공식 자료)",
"footer":"출처: FDA 유전자치료 장기 추적 안내서(2020.1) · FDA CAR-T 세포 제품 안내서(2024.1) · EU 첨단치료의약품 규정 1394/2007\n치료 적합성은 담당 의료진이 판단합니다. 그림: FTH 자체 제작 일러스트",
"meta":{"creator":"FTH 에프티에이치 (104.seoul.kr)","rights":"© 2026 FTH 에프티에이치. 자체 제작 일러스트","source":"https://104.seoul.kr/kr/","keywords":["세포치료제 장기 추적 관찰","장기추적조사","CAR-T 추적","첨단치료의약품","FTH"],"title":"세포치료제 장기 추적 관찰, 해외 규제 기관이 정한 기간은?","description":"미국 FDA의 제품별 장기 추적 기간, CAR-T 15년 추적, 유럽연합의 30년 자료 보관 기준.",
"alt_cover":"세포치료제 장기 추적 관찰 대표 그림: 의사와 서류 폴더 캐릭터가 유전자 변형 세포 15년 추적, AAV 벡터 5년 이내, 유럽 기록 보관 30년 이상을 소개하는 일러스트"},
"file_ko":"세포치료제-장기추적"}
s1=copy.deepcopy(base); s1["info_title"]={"lines":["[[FDA 권고]]","{{제품별 추적 기간}}"]}; s1["summary"]="제품이 몸에 남는 방식에 따라 달라요"
s1["meta"]["alt_info"]="FDA 장기 추적 관찰 기간 그림: 삽입 벡터 15년, 유전자 편집 제품 최대 15년, 헤르페스·미생물 벡터 최대 15년, AAV 벡터 최대 5년"
s1["sections"]=[{"type":"list","title":"추적 기간","color":"sky","character":"folder","items":[{"head":"15년","text":"유전자 삽입 벡터"},{"head":"최대 15년","text":"유전자 편집 제품"},{"head":"최대 15년","text":"헤르페스·미생물 벡터"},{"head":"최대 5년","text":"AAV 벡터"}]}]
s2=copy.deepcopy(base); s2["file_ko"]+="-2"; s2["info_title"]={"lines":["[[CAR-T 세포]]","{{15년 추적}}"]}; s2["summary"]="치료가 끝나도 확인은 이어져요"
s2["meta"]["alt_info"]="CAR-T 세포치료제 추적 그림: 유전자가 삽입된 CAR-T 세포 투여 뒤 15년 추적, 처음 5년 해마다 신체 검사, 개발사가 멈춰도 이어지는 추적 계획"
s2["sections"]=[{"type":"steps","title":"추적 흐름","color":"mint","character":"doctor","items":[{"title":"투여","sub":"유전자 삽입 CAR-T"},{"title":"처음 5년","sub":"해마다 신체 검사"},{"title":"15년까지","sub":"정해진 일정으로 확인"},{"title":"추적 계획","sub":"개발사가 멈춰도 계속"}]}]
s3=copy.deepcopy(base); s3["file_ko"]+="-3"; s3["info_title"]={"lines":["[[유럽연합]]","{{추적 기준}}"]}; s3["summary"]="첨단치료의약품 규정 1394/2007"
s3["meta"]["alt_info"]="유럽연합 첨단치료의약품 추적 기준 그림: 제14조 판매 후 효과·이상 반응 추적, 제15조 제품과 환자 연결 기록, 자료 보관 최소 30년"
s3["sections"]=[{"type":"stats","title":"핵심 기준","color":"lemon","character":"folder","lead":"판매 허가 뒤에도 이어지는 확인","items":[{"value":"제14조","label":"효과·이상 반응 추적","note":"허가 신청 때 계획"},{"value":"제15조","label":"제품·환자 연결 기록","note":"병원도 기록 유지"},{"value":"30년+","label":"자료 보관","note":"유효기간 종료 뒤"}]}]
for i,s in enumerate([s1,s2,s3],1): json.dump(s,open(f'spec{"" if i==1 else i}.json','w'),ensure_ascii=False,indent=1)
