import json,copy
base={"slug":"meds","site":"104.seoul.kr",
"cover":{"tag":"기초·준비 · 복용약","lines":["[[줄기세포 치료 전]]","{{복용약 정리}}"],"sub":"처방약·일반약·건강식품까지 의료진에게 알려요","badges":[{"value":"7일 전","label":"비타민 E·어유 (의료진 지시 우선)"},{"value":"48시간 전","label":"소염진통제 (의료진 지시 우선)"}],"characters":["doctor","folder","patient"]},
"source_line":"(출처: MSK 환자 안내·미국 FDA)",
"footer":"출처: MSK About Bone Marrow Harvesting(2026.8.31), MSK 성분 확인 안내(2024.2.2), 미국 FDA 소비자 안내\n중단 여부와 시기는 담당 의료진이 정합니다. 그림: FTH 자체 제작 일러스트",
"meta":{"creator":"FTH 에프티에이치 (104.seoul.kr)","rights":"© 2026 FTH 에프티에이치. 자체 제작 일러스트","source":"https://104.seoul.kr/kr/","keywords":["줄기세포 치료 전 복용약","복용약 정리","건강식품","FTH"],"title":"줄기세포 치료 전 복용약 정리, 의료진에게 무엇을 알릴까?","description":"줄기세포 치료 전 의료진에게 알릴 처방약·일반약·건강식품과 출혈에 영향을 주는 성분 정리.",
"alt_cover":"줄기세포 치료 전 복용약 정리 대표 그림: 약 봉투와 건강식품 병, 복용약 목록을 들고 의사와 이야기하는 환자 캐릭터 일러스트"},
"file_ko":"줄기세포-치료-전-복용약"}
specs=[]
s1=copy.deepcopy(base); s1["info_title"]={"lines":["[[복용약을]]","{{알려야 하는 이유}}"]}; s1["summary"]="세포 채취와 치료를 안전하게 하려고요"
s1["meta"]["alt_info"]="복용약을 알려야 하는 이유 그림: 골수를 억제하는 약은 줄기세포 수에 영향을 줄 수 있어 의료진 지시로 잠시 쉴 수 있음, 출혈에 영향을 주는 약은 채취 시술에 영향, GLP-1 약은 시술 전 식사 지시가 따로 있음"
s1["sections"]=[{"type":"list","title":"MSK 골수 채취 안내","color":"sky","character":"doctor","items":[{"head":"골수 억제 약","text":"의료진 지시로 잠시 쉴 수 있어요"},{"head":"출혈 관련 약","text":"채취 중·후 출혈에 영향을 줘요"},{"head":"GLP-1 체중 감량 약","text":"시술 전 식사 지시가 따로 있어요"}]},{"type":"note","title":"모두 알리기","color":"mint","character":"folder","text":"처방약·일반약·패치·크림까지 빠짐없이 알려요"}]
s2=copy.deepcopy(base); s2["file_ko"]+="-2"; s2["info_title"]={"lines":["[[출혈에 영향을 주는]]","{{약과 건강식품}}"]}; s2["summary"]="실제 중단 시기는 담당 의료진이 정해요"
s2["meta"]["alt_info"]="출혈에 영향을 주는 약과 건강식품 그림: 아스피린은 의료진 지시 없이 끊지 않음(조정 시 7일 전), 소염진통제 48시간 전, 비타민 E와 어유 7일 전, 항응고제는 의료진 지시, 중단 여부와 시기는 의료진이 정함"
s2["sections"]=[{"type":"stats","title":"MSK 수술 전 일반 안내","color":"peach","character":"calendar","lead":"중단 여부와 시기는 의료진 지시를 따라요","items":[{"value":"의료진 지시","label":"아스피린","note":"스스로 끊지 않기 · 조정 시 7일 전"},{"value":"48시간 전","label":"소염진통제","note":"이부프로펜·나프록센"},{"value":"7일 전","label":"비타민 E·어유","note":"이 성분이 든 보충제 포함"}]},{"type":"note","title":"항응고제","color":"lilac","character":"shield","text":"복용 사실을 알리고, 스스로 끊지 말고 의료진 지시를 따라요"}]
s3=copy.deepcopy(base); s3["file_ko"]+="-3"; s3["info_title"]={"lines":["[[복용약 목록]]","{{이렇게 만들어요}}"]}; s3["summary"]="성분명은 영어로도 함께 적어요"
s3["meta"]["alt_info"]="복용약 목록 만드는 법 그림: 처방약, 일반약, 패치와 크림, 건강식품 성분표, 약 알레르기 다섯 칸으로 정리한 체크리스트"
s3["sections"]=[{"type":"list","title":"목록에 넣을 것","color":"lemon","character":"folder","items":[{"head":"처방약","text":"이름·성분·용량·횟수·이유"},{"head":"일반약","text":"가끔 먹는 진통제·감기약"},{"head":"패치·크림","text":"붙이는 약과 바르는 약"},{"head":"건강식품","text":"비타민·어유·허브와 성분표 사진"},{"head":"약 알레르기","text":"최근 수술·시술 기록도 함께"}]}]
for i,s in enumerate([s1,s2,s3],1): json.dump(s,open(f'spec{"" if i==1 else i}.json','w'),ensure_ascii=False,indent=1)
