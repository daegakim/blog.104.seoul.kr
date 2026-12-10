import json,copy
base={"slug":"hospital-exemption","site":"104.seoul.kr",
"cover":{"tag":"해외 제도 · 유럽연합","lines":["[[병원 예외 조항]]","{{Hospital Exemption}}"],"sub":"병원 안에서 환자 한 사람을 위해 만드는 세포치료","badges":[{"value":"제28조","label":"2007년 첨단치료의약품 규정"},{"value":"회원국","label":"국가 당국이 제조 허가"}],"characters":["doctor","folder","patient"]},
"source_line":"(출처: 해외 학술지·병원 공개 자료)",
"footer":"출처: Trias 외 Bone Marrow Transplant 2022 · Sánchez-Guijo 외 2023 · 유럽혈액연맹 HemaSphere 2025 · Hospital Clínic 2026\n치료 적합성은 담당 의료진이 판단합니다. 그림: FTH 자체 제작 일러스트",
"meta":{"creator":"FTH 에프티에이치 (104.seoul.kr)","rights":"© 2026 FTH 에프티에이치. 자체 제작 일러스트","source":"https://104.seoul.kr/kr/","keywords":["병원 예외 조항","Hospital Exemption","첨단치료의약품","세포치료","FTH"],"title":"유럽 병원 예외 조항(Hospital Exemption)이란? 세포치료 제공 방식","description":"유럽연합 병원 예외 조항의 근거, 조건, 스페인 허가 사례와 개정 방향을 해외 자료로 정리.",
"alt_cover":"유럽 병원 예외 조항 대표 그림: 의사와 서류 폴더 캐릭터가 병원 안에서 환자 한 사람을 위해 세포치료제를 만드는 경로를 설명하는 일러스트"},
"file_ko":"병원-예외-조항"}
s1=copy.deepcopy(base); s1["info_title"]={"lines":["[[병원 예외 조항]]","{{다섯 가지 조건}}"]}; s1["summary"]="모두 지켜야 병원 안에서 만들 수 있어요"
s1["meta"]["alt_info"]="병원 예외 조항 조건 그림: 비정기 제조, 같은 회원국 안 병원, 의사 단독 책임, 환자 한 사람 처방, 국가 당국 제조 허가의 다섯 가지 조건"
s1["sections"]=[{"type":"list","title":"규정 제28조 조건","color":"sky","character":"doctor","items":[{"head":"비정기 제조","text":"품질 기준을 지키되 대량 생산하지 않음"},{"head":"장소","text":"만든 회원국 안의 병원에서 사용"},{"head":"책임","text":"의사 한 사람의 전문적 책임"},{"head":"처방","text":"환자 한 사람을 위한 맞춤 제품"},{"head":"국가 관리","text":"제조 허가·추적·약물 감시"}]}]
s2=copy.deepcopy(base); s2["file_ko"]+="-2"; s2["info_title"]={"lines":["[[스페인]]","{{병원 예외 허가 사례}}"]}; s2["summary"]="줄기세포 제품이 먼저 허가됐어요"
s2["meta"]["alt_info"]="스페인 병원 예외 허가 사례 그림: 2019년 1월 척수 손상 후유증 대상 자기 골수 중간엽줄기세포 제품 NC1, 2021년 2월 25세 초과 성인 재발·불응성 급성 림프모구 백혈병 대상 CAR-T 세포치료제 ARI-0001"
s2["sections"]=[{"type":"list","title":"허가 순서","color":"mint","character":"folder","items":[{"head":"2019년 1월 · NC1","text":"자기 골수 중간엽줄기세포와 자기 혈장, 만성 외상성 척수 손상 후유증"},{"head":"2021년 2월 · ARI-0001","text":"CAR-T 세포치료제, 25세 초과 성인 재발·불응성 급성 림프모구 백혈병"}]}]
s3=copy.deepcopy(base); s3["file_ko"]+="-3"; s3["info_title"]={"lines":["[[ARI-0001]]","{{2상 시험 결과}}"]}; s3["summary"]="스페인 9개 병원, 성인 32명 (2026년 2월 발표)"
s3["meta"]["alt_info"]="ARI-0001 2상 시험 결과 그림: 스페인 9개 병원 성인 32명, 28일째 미세 잔존 질환 미검출 완전 관해 84%, 3개월 안 완전 관해 87%, 12개월 전체 생존율 80%"
s3["sections"]=[{"type":"stats","title":"CART19-BE-02 결과","color":"lemon","character":"doctor","lead":"Lancet Haematology 2026 보고","items":[{"value":"84%","label":"28일째 완전 관해","note":"미세 잔존 질환 미검출"},{"value":"87%","label":"3개월 안 완전 관해"},{"value":"80%","label":"12개월 전체 생존율"}]}]
for i,s in enumerate([s1,s2,s3],1): json.dump(s,open(f'spec{"" if i==1 else i}.json','w'),ensure_ascii=False,indent=1)
