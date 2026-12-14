import json,copy
base={"slug":"fda-rmat","site":"104.seoul.kr",
"cover":{"tag":"미국 제도 · 재생의료","lines":["[[FDA RMAT 지정]]","{{대상과 지원 내용}}"],"sub":"재생의학 첨단치료 지정 제도","badges":[{"value":"60일","label":"지정 여부 통보 기한"},{"value":"193건","label":"2025.9 기준 누적 지정"}],"characters":["doctor","folder","patient"]},
"source_line":"(출처: 미국 FDA 공식 자료)",
"footer":"출처: FDA RMAT 안내(2025.11.4 갱신) · FDA 개정 초안 안내서(2025.9) · CBER RMAT 통계(2025.9.30 기준)\n치료 적합성은 담당 의료진이 판단합니다. 그림: FTH 자체 제작 일러스트",
"meta":{"creator":"FTH 에프티에이치 (104.seoul.kr)","rights":"© 2026 FTH 에프티에이치. 자체 제작 일러스트","source":"https://104.seoul.kr/kr/","keywords":["FDA RMAT 지정","재생의학 첨단치료","첨단재생의학치료제","세포치료 신속 개발","FTH"],"title":"FDA RMAT 지정이란? 재생의학 첨단치료 대상과 지원 내용","description":"미국 FDA의 재생의학 첨단치료(RMAT) 지정 대상 세 가지 조건, 지정 뒤 지원 내용, 신청 방법과 누적 통계.",
"alt_cover":"FDA RMAT 지정 대표 그림: 의사와 서류 폴더 캐릭터가 재생의학 첨단치료 지정 제도, 60일 안 통보, 2025년 9월 기준 누적 193건 지정을 소개하는 일러스트"},
"file_ko":"FDA-RMAT-지정"}
s1=copy.deepcopy(base); s1["info_title"]={"lines":["[[RMAT 지정]]","{{세 가지 조건}}"]}; s1["summary"]="세 조건을 모두 갖춰야 해요"
s1["meta"]["alt_info"]="FDA RMAT 지정 세 가지 조건 그림: 세포치료·조직공학 제품 등 재생의료 치료제일 것, 중대한 질환을 치료하려는 것, 미충족 의료 수요를 해결할 가능성을 보이는 초기 임상 근거"
s1["sections"]=[{"type":"list","title":"지정 조건","color":"sky","character":"folder","items":[{"head":"제품","text":"세포치료·조직공학 제품 등"},{"head":"질환","text":"중대한 질환을 치료하려는 것"},{"head":"근거","text":"사람 대상 초기 임상 근거"},{"head":"제외","text":"361조만 적용되는 세포·조직 제품"}]}]
s2=copy.deepcopy(base); s2["file_ko"]+="-2"; s2["info_title"]={"lines":["[[지정되면]]","{{받는 지원}}"]}; s2["summary"]="지정은 승인과 같지 않아요"
s2["meta"]["alt_info"]="FDA RMAT 지정 뒤 받는 지원 그림: 1상부터 FDA와 개발 계획 논의, 순차 심사, 대리 평가지표를 쓰는 가속 승인 논의, 조건이 맞으면 우선 심사 6개월 목표"
s2["sections"]=[{"type":"steps","title":"개발 단계별 지원","color":"mint","character":"doctor","items":[{"title":"1상부터","sub":"FDA와 개발 계획 논의"},{"title":"순차 심사","sub":"자료를 나눠 제출"},{"title":"가속 승인","sub":"대리 평가지표 논의"},{"title":"우선 심사","sub":"조건이 맞으면 6개월 목표"}]}]
s3=copy.deepcopy(base); s3["file_ko"]+="-3"; s3["info_title"]={"lines":["[[숫자로 본]]","{{RMAT 지정 현황}}"]}; s3["summary"]="2025년 9월 30일 기준 FDA 통계"
s3["meta"]["alt_info"]="FDA RMAT 지정 현황 그림: 2025년 9월 30일 기준 누적 신청 388건, 지정 193건, 2025 회계연도 신청 91건, RMAT 지정 뒤 승인된 제품 14개"
s3["sections"]=[{"type":"stats","title":"누적 통계","color":"lemon","character":"folder","lead":"2017 회계연도부터 합친 수","items":[{"value":"388건","label":"누적 신청","note":"연도별 합계"},{"value":"193건","label":"지정","note":"연도별 합계"},{"value":"14개","label":"승인 제품","note":"RMAT 지정 뒤"}]}]
for i,s in enumerate([s1,s2,s3],1): json.dump(s,open(f'spec{"" if i==1 else i}.json','w'),ensure_ascii=False,indent=1)
