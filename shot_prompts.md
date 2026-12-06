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
