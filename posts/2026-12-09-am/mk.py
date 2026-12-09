import json,copy
base={"slug":"expanded-access","site":"104.seoul.kr",
"cover":{"tag":"해외 제도 · 미국 FDA","lines":["[[FDA 확대 접근]]","{{동정적 사용이란?}}"],"sub":"임상시험 밖에서 시험 단계 제품을 쓰는 예외 경로","badges":[{"value":"30일","label":"비응급 개별 신청 대기 (FDA가 더 일찍 알릴 수 있음)"},{"value":"의사·회사","label":"신청 주체 (환자 직접 신청 아님)"}],"characters":["doctor","folder","patient"]},
"source_line":"(출처: 미국 FDA 확대 접근 안내)",
"footer":"출처: U.S. FDA Expanded Access — Information for Patients·Physicians·How to Submit a Request\n신청 가능 여부와 치료 적합성은 담당 의료진이 판단합니다. 그림: FTH 자체 제작 일러스트",
"meta":{"creator":"FTH 에프티에이치 (104.seoul.kr)","rights":"© 2026 FTH 에프티에이치. 자체 제작 일러스트","source":"https://104.seoul.kr/kr/","keywords":["FDA 확대 접근","동정적 사용","Form FDA 3926","FTH"],"title":"미국 FDA 확대 접근(동정적 사용)이란? 신청 주체와 절차","description":"미국 FDA 확대 접근(동정적 사용) 제도의 대상 조건, 신청 주체, 절차와 비용을 FDA 안내로 정리.",
"alt_cover":"미국 FDA 확대 접근 제도 대표 그림: 서류 폴더를 든 의사와 환자 캐릭터가 신청 주체와 절차를 함께 확인하는 일러스트"},
"file_ko":"FDA-확대-접근-제도"}
s1=copy.deepcopy(base); s1["info_title"]={"lines":["[[FDA가 보는]]","{{다섯 가지 기준}}"]}; s1["summary"]="모두 맞아야 진행할 수 있어요"
s1["meta"]["alt_info"]="FDA 확대 접근 대상 조건 그림: 중증이거나 생명을 위협하는 질환, 비교할 만한 치료법 없음, 임상시험 참여 불가, 이익이 위험을 정당화, 임상시험 진행을 방해하지 않음의 다섯 가지 판단 기준"
s1["sections"]=[{"type":"list","title":"FDA 판단 기준","color":"sky","character":"doctor","items":[{"head":"질환","text":"중증이거나 생명을 위협하는 질환"},{"head":"다른 치료법","text":"비교할 만한 치료법이 없음"},{"head":"임상시험","text":"다른 시험으로 받을 수 없음"},{"head":"이익과 위험","text":"기대 이익이 위험을 정당화"},{"head":"개발 영향","text":"승인용 임상시험을 방해하지 않음"}]}]
s2=copy.deepcopy(base); s2["file_ko"]+="-2"; s2["info_title"]={"lines":["[[누가]]","{{신청하나요?}}"]}; s2["summary"]="다섯 참여자가 모두 동의해야 시작해요"
s2["meta"]["alt_info"]="확대 접근 신청 주체 그림: 환자는 의사와 의논, 면허 의사는 서류 제출과 치료 감독, 회사는 제품 제공 결정, IRB는 계획과 동의서 검토, FDA는 진행 여부 결정"
s2["sections"]=[{"type":"list","title":"참여자별 역할","color":"mint","character":"folder","items":[{"head":"환자","text":"의사와 의논하고 동의서에 서명"},{"head":"면허 의사","text":"서류 제출·치료 감독·결과 보고"},{"head":"제조 회사","text":"제품 제공 여부 결정"},{"head":"IRB","text":"치료 계획과 동의서 검토"},{"head":"미국 FDA","text":"진행 가능 여부 결정"}]}]
s3=copy.deepcopy(base); s3["file_ko"]+="-3"; s3["info_title"]={"lines":["[[신청 절차]]","{{여섯 단계}}"]}; s3["summary"]="응급이면 전화로 먼저 요청할 수 있어요"
s3["meta"]["alt_info"]="확대 접근 신청 절차 그림: 임상시험 확인, 회사 동의, Form FDA 3926 제출, IRB 승인, 설명 동의, FDA 접수 30일 뒤나 FDA 통보 뒤 시작과 결과 보고의 여섯 단계"
s3["sections"]=[{"type":"list","title":"비응급 개별 환자 신청","color":"lemon","character":"calendar","items":[{"head":"1. 임상시험 확인","text":"참여할 수 있는 시험이 없는지 확인"},{"head":"2. 회사 동의","text":"제품 제공 요청·허가 문서(LOA)"},{"head":"3. 서류 제출","text":"Form FDA 3926"},{"head":"4. IRB 승인","text":"위원장 동의로 갈음 요청 가능"},{"head":"5. 설명 동의","text":"IRB가 승인한 서면 동의서"},{"head":"6. 시작과 보고","text":"접수 30일 뒤나 FDA 통보 뒤 시작·결과 요약 제출"}]}]
for i,s in enumerate([s1,s2,s3],1): json.dump(s,open(f'spec{"" if i==1 else i}.json','w'),ensure_ascii=False,indent=1)
