---
name: surfers-certificate
description: Use when the user asks to create/발급 a 수강확인증 (course attendance certificate) for 서퍼스 (Surfers) — e.g. "수강확인증 만들어줘", "수강증명서 발급", "OO님 수강확인증". Produces an A4 수강확인증 PDF (one page per student) with 수강기관명, 과정명, 수강자명, 수강기간, 수강료, 발급일, and the 인트린직 company stamp.
---

# 서퍼스 수강확인증 생성

`make_cert.py`가 `template.html`을 채워 **HTML과 A4 PDF**를 만든다. 수강생 1명당 1장이고, 여러 명이면 한 PDF에 여러 장이 들어간다.

양식 칸: 수강기관명, 과정명, 수강자명, 수강기간, 수강료, 발급일, 발급자와 도장. 다섯 항목은 모두 필수이고, 학교나 소속 칸은 없다.

## 입력 수집

- **수강생 성명** (필수). 여러 명 가능.
- **수강기관명** (기본: `서퍼스 (인트린직)`)
- **과정명**, **수강기간**, **수강료**: 사용자에게 받아서 그대로 쓴다. 없으면 묻는다.
- 과정명은 `{강의명} ({기수}기)`, 수강기간은 `2026년 11월 21일, 11월 28일 (총 10시간)`, 수강료는 실제 결제액으로 쓴다.
- 발급일 (기본: 오늘)
- 발급자 (기본: `서퍼스 (인트린직)`). "학원" 같은 명칭은 쓰지 않는다.

## 실행

1. 스크래치패드에 spec.json 작성:
```json
{"course":"클로드 마스터클래스 (22기)","hours":"2026년 11월 21일, 11월 28일 (총 10시간)",
 "date":[2026,12,10],"students":[{"name":"홍길동","fee":349000}]}
```
수강료가 모두 같으면 최상위에 `"fee"` 하나만 둬도 된다. 기관명을 바꾸려면 `"institution"`을 넣는다.
```json
{"institution":"서퍼스 (인트린직)","fee":399000, "...": "..."}
```
2. `python3 ~/.claude/skills/surfers-certificate/make_cert.py spec.json <스크래치패드 출력폴더>`
3. 시각 확인: `qlmanage -t -s 900 -o <폴더> <PDF>`로 PNG를 만들어 한 번 본다. 출력의 `pages`가 수강생 수와 같은지 대조한다.

## 결과물 전달

- PDF를 `SendUserFile`로 전달한다.
- 도장은 `signature.svg`(인트린직 인장)를 `(인)` 위에 겹쳐 인라인으로 넣는다.
- 사용자가 링크를 원하면 HTML을 Artifact로 발행한다. 요청받지 않은 다른 산출물은 만들지 않는다.
