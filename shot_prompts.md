# GRWM 36s — 생성 프롬프트 기록 (Higgsfield)

공통: 9:16, 720p, Seedance 2.5 omni_reference, 고정 폰 카메라(손에 든 컷만 약한 흔들림), 실시간 속도(슬로모션 금지), 창문 자연광(왼쪽), 뷰티 필터/시네마 조명 금지.
인물 기준 이미지: `assets/gen/ref_gray_a.png`(쌩얼·회색티·집게핀) → `assets/gen/ref_done.png`(화장 후·가디건·숄더백). 모든 클립은 이 이미지를 참조해 같은 얼굴 유지.

| 클립 | 길이 | 내용 |
|---|---|---|
| c1_final_look | 4s | 완성 착장, 가방끈 올리고 카메라 흘끗 (손에 든 셀피) |
| c2_clip_bangs | 6s | 회색티, 집게핀 고정, 카메라 확인 → 거울 |
| c3_base | 6s | 선크림 → 쿠션 두드리기(손이 볼에 닿음) |
| c4_blush_lip | 8s | 블러셔 → MLBB 립 → 뚜껑 닫기 → 집게핀 풀기 |
| c5_cardigan_lift | 4s | 가디건을 카메라 앞으로 들어 화면 가림 (1차 시도 필터 오탐 → 프롬프트 단순화 후 재생성) |
| c6_cardigan_on | 5s | 가디건 입고 소매 정리, 가방 걸기 (하단 치마 노출 → 상체 크롭 처리) |
| c7_full_body | 7s | 전신 착장, 옷매무새 정리 |
| c8_cover_lens | 4s | 렌즈를 손으로 덮기 (루프) |

BGM: ElevenLabs Music v2.5 instrumental ~105 BPM → `assets/audio/bgm.mp3`. 교체하려면 같은 이름으로 덮어쓰고 `python3 scripts/render.py`.

## v2 — 피부 실사화 (노션 「보통의 하루」 제작 레시피 적용)
공통 STYLE: `Photorealistic Korean drama, real-life documentary feel, shot on a phone, soft overcast window daylight, flat low contrast, slightly desaturated cool tones, soft film grain, matte natural skin with visible pores and imperfections, no glossy, oily or plastic-looking skin, no beauty filter, real-time speed, no slow motion`
- 화장 후 기준 이미지 재생성: `assets/gen/ref_done_v2.png` (얇게 얹힌 화장, 모공·불균일한 톤 유지)
- 다시 만든 클립(720p 직접 생성, 드래프트 확정 안 씀): c1·c2·c3·c4·c6·c8 → `*_v2.mp4`. c5(가디건 전환)·c7(전신)은 v1 클립 유지.
- v3 화장 확장(총 36초 유지): c9 컨실러, c10 아이섀도(팔레트+브러시), c11 뷰러→마스카라 추가. 순서: 선크림·쿠션 → 컨실러 → 아이섀도 → 뷰러·마스카라 → 블러셔 → 립 → 집게핀 풀기. 도입부·착장 구간을 줄여 화장에 약 20초 배분.
- c1·c8은 1차에서 머리가 묶여 나와서 "머리 내림, 가르마, 묶음·클립 없음"을 명시해 재생성.
