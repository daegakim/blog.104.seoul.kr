import json,copy
base={"slug":"uk-mhra-atmp","site":"104.seoul.kr",
"cover":{"tag":"영국 제도 · 첨단치료","lines":["[[영국 MHRA]]","{{첨단치료의약품 제도}}"],"sub":"병원 예외 · 스페셜 · 현장 제조","badges":[{"value":"30년","label":"병원 예외 추적 기록 보관"},{"value":"2025.7.23","label":"현장 제조 규정 시행"}],"characters":["doctor","folder","patient"]},
"source_line":"(출처: 영국 MHRA 공식 안내)",
"footer":"출처: MHRA ATMP 안내(2026.9.11 갱신) · MHRA 병원 예외 안내서 · MHRA 보도자료(2025.7.23)\n치료 적합성은 담당 의료진이 판단합니다. 그림: FTH 자체 제작 일러스트",
"meta":{"creator":"FTH 에프티에이치 (104.seoul.kr)","rights":"© 2026 FTH 에프티에이치. 자체 제작 일러스트","source":"https://104.seoul.kr/kr/","keywords":["영국 MHRA 첨단치료의약품","병원 예외","스페셜 제도","현장 제조","FTH"],"title":"영국 MHRA 첨단치료의약품, 허가받지 않은 세포치료는 어떻게 쓰나요?","description":"영국 MHRA의 첨단치료의약품 제도에서 허가받지 않은 제품이 쓰이는 병원 예외·스페셜 제도와 2025년 현장 제조 규정.",
"alt_cover":"영국 MHRA 첨단치료의약품 제도 대표 그림: 의사와 서류 폴더 캐릭터가 병원 예외, 스페셜 제도, 2025년 현장 제조 규정을 차례로 소개하는 일러스트"},
"file_ko":"영국-첨단치료의약품"}
s1=copy.deepcopy(base); s1["info_title"]={"lines":["[[허가받지 않은 제품이]]","{{쓰이는 두 길}}"]}; s1["summary"]="두 제도 모두 MHRA 제조 허가가 필요해요"
s1["meta"]["alt_info"]="영국에서 허가받지 않은 첨단치료의약품이 쓰이는 두 길 그림: 병원 예외는 의사 처방에 맞춘 비정기 제조와 병원 안 사용, 스페셜 제도는 동등한 허가 제품이 없을 때 환자 한 사람을 위해 제조하거나 수입"
s1["sections"]=[{"type":"list","title":"두 제도 비교","color":"sky","character":"folder","items":[{"head":"병원 예외","text":"의사 처방에 맞춘 비정기 제조"},{"head":"사용 장소","text":"영국 병원 안에서만"},{"head":"스페셜 제도","text":"동등한 허가 제품이 없을 때"},{"head":"공급","text":"영국 제조 또는 수입"}]}]
s2=copy.deepcopy(base); s2["file_ko"]+="-2"; s2["info_title"]={"lines":["[[병원 예외]]","{{관리 기준}}"]}; s2["summary"]="MHRA 병원 예외 안내서 기준"
s2["meta"]["alt_info"]="영국 병원 예외 제품의 관리 기준 그림: 범주별 제조 허가, 중대한 이상 반응 MHRA 보고, 추적 기록 30년 보관, 해마다 배치 수 보고"
s2["sections"]=[{"type":"stats","title":"지켜야 할 것","color":"mint","character":"doctor","lead":"제조소·병원·의사 모두 책임","items":[{"value":"3개 범주","label":"제조 허가","note":"유전자·체세포·조직공학"},{"value":"30년","label":"추적 기록 보관","note":"허가 보유자"},{"value":"해마다","label":"활동 보고","note":"배치 수·단위 수"}]}]
s3=copy.deepcopy(base); s3["file_ko"]+="-3"; s3["info_title"]={"lines":["[[2025년]]","{{현장 제조 규정}}"]}; s3["summary"]="2025년 7월 23일 시행"
s3["meta"]["alt_info"]="영국 2025년 현장 제조 규정 그림: 2025년 7월 23일 시행, 중앙 관리 시설의 지침과 감독, 병원에서 마지막 제조 단계, 세포·유전자 치료제 포함"
s3["sections"]=[{"type":"steps","title":"현장 제조 흐름","color":"lemon","character":"folder","items":[{"title":"중앙 관리 시설","sub":"지침과 감독"},{"title":"병원·지역 현장","sub":"마지막 제조 단계"},{"title":"환자 가까이","sub":"맞춤 치료제 사용"},{"title":"대상","sub":"세포·유전자 치료제 등"}]}]
for i,s in enumerate([s1,s2,s3],1): json.dump(s,open(f'spec{"" if i==1 else i}.json','w'),ensure_ascii=False,indent=1)
