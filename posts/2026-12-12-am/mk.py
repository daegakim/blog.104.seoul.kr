import json,copy
base={"slug":"regen-insurance","site":"104.seoul.kr",
"cover":{"tag":"일본 제도 · 건강보험","lines":["[[재생의료 제품]]","{{보험 적용 조건}}"],"sub":"승인과 공정 가격 등재를 거친 제품만","badges":[{"value":"72,716,528엔","label":"아쿠고 공정 가격"},{"value":"87,430엔","label":"고액 요양비 상한 예시"}],"characters":["doctor","folder","patient"]},
"source_line":"(출처: 산바이오·스미토모파마 공지, 후생노동백서 2025)",
"footer":"출처: SanBio 공지(2026.6.3) · Sumitomo Pharma 공지(2026.3.6) · 후생노동백서 2025\n치료 적합성은 담당 의료진이 판단합니다. 그림: FTH 자체 제작 일러스트",
"meta":{"creator":"FTH 에프티에이치 (104.seoul.kr)","rights":"© 2026 FTH 에프티에이치. 자체 제작 일러스트","source":"https://104.seoul.kr/kr/stem-cell/other/japan-regulation/","keywords":["일본 재생의료 보험 적용","줄기세포 치료 보험","재생의료 제품 공정 가격","고액 요양비","FTH"],"title":"일본 재생의료 보험 적용, 어떤 제품이 보험으로 쓰이나요?","description":"일본에서 건강보험이 적용되는 재생의료 제품의 조건, 아쿠고 공정 가격, 고액 요양비 제도로 본 환자 부담.",
"alt_cover":"일본 재생의료 보험 적용 대표 그림: 의사와 서류 폴더 캐릭터가 국가 승인과 공정 가격 등재를 거쳐 건강보험으로 쓰이는 재생의료 제품의 흐름을 설명하는 일러스트"},
"file_ko":"재생의료-보험-적용"}
s1=copy.deepcopy(base); s1["info_title"]={"lines":["[[보험 적용까지]]","{{네 단계}}"]}; s1["summary"]="승인된 질환과 조건 안에서만 보험이 돼요"
s1["meta"]["alt_info"]="일본 재생의료 제품이 보험으로 쓰이기까지 네 단계 그림: 임상시험, 제조·판매 승인, 공정 가격 등재, 지정된 의료기관에서 사용"
s1["sections"]=[{"type":"steps","title":"보험 적용 순서","color":"sky","character":"folder","items":[{"title":"임상시험","sub":"사람 대상 자료"},{"title":"제조·판매 승인","sub":"조건부·기한부 포함"},{"title":"공정 가격 등재","sub":"나라가 가격 결정"},{"title":"의료기관 사용","sub":"요건 갖춘 곳"}]}]
s2=copy.deepcopy(base); s2["file_ko"]+="-2"; s2["info_title"]={"lines":["[[2026년]]","{{보험 적용 진행 제품}}"]}; s2["summary"]="회사 공지로 본 승인·출시 일정"
s2["meta"]["alt_info"]="2026년 일본 보험 적용이 진행 중인 줄기세포 제품 그림: 아쿠고 공정 가격 72,716,528엔과 2026년 5월 21일 출시, 암셰프리 2026년 3월 6일 조건부·기한부 승인"
s2["sections"]=[{"type":"list","title":"제품별 정리","color":"mint","character":"doctor","items":[{"head":"아쿠고","text":"공정 가격 72,716,528엔"},{"head":"5월 21일","text":"아쿠고 출시(2026년)"},{"head":"암셰프리","text":"2026년 3월 6일 조건부·기한부 승인"},{"head":"등재 뒤","text":"스미토모파마가 판매 담당"}]}]
s3=copy.deepcopy(base); s3["file_ko"]+="-3"; s3["info_title"]={"lines":["[[고액 요양비]]","{{계산 예시}}"]}; s3["summary"]="70세 미만, 연소득 약 370만에서 770만엔"
s3["meta"]["alt_info"]="일본 고액 요양비 계산 예시 그림: 70세 미만 연소득 약 370만에서 770만엔, 의료비 100만엔, 창구 부담 30만엔, 상한 87,430엔, 돌려받는 금액 212,570엔"
s3["sections"]=[{"type":"stats","title":"한 달 의료비 100만엔일 때","color":"lemon","character":"folder","lead":"후생노동백서 2025 예시","items":[{"value":"30만엔","label":"창구 부담","note":"본인 부담 30%"},{"value":"87,430엔","label":"한 달 상한","note":"소득별로 다름"},{"value":"212,570엔","label":"돌려받는 몫","note":"보험자에 청구"}]}]
for i,s in enumerate([s1,s2,s3],1): json.dump(s,open(f'spec{"" if i==1 else i}.json','w'),ensure_ascii=False,indent=1)
