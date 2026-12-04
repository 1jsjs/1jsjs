<p align="right"><a href="https://github.com/1jsjs">English</a> &nbsp; / &nbsp; <strong>한국어</strong></p>

<a href="https://parkjinsu.com"><img src="./assets/pixel/header-dark.svg#gh-dark-mode-only" width="100%" alt="픽셀로 그린 박진수의 방. 모니터에는 최근 커밋이 흐르고, 창밖은 지금 서울 날씨입니다. 선반에는 프로젝트마다 물건이 하나씩 놓여 있고, 영화 포스터 옆에 회색 고양이가 앉아 있습니다." /></a><a href="https://parkjinsu.com"><img src="./assets/pixel/header-light.svg#gh-light-mode-only" width="100%" alt="픽셀로 그린 박진수의 방. 모니터에는 최근 커밋이 흐르고, 창밖은 지금 서울 날씨입니다. 선반에는 프로젝트마다 물건이 하나씩 놓여 있고, 영화 포스터 옆에 회색 고양이가 앉아 있습니다." /></a>

<sub>모니터에는 최근 공개 커밋이 흐르고, 창밖은 지금 서울 날씨입니다. 책상의 책은 제가 많이 쓰는 언어이고, 선반에는 아래 프로젝트마다 물건이 하나씩 놓여 있습니다.</sub>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/pixel/about-light.svg" />
  <img src="./assets/pixel/about-dark.svg" width="100%" alt="박진수 소개: 웹 서비스와 아이폰·맥 앱을 만듭니다" />
</picture>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/pixel/stats-light.svg" />
  <img src="./assets/pixel/stats-dark.svg" width="100%" alt="올해 커밋, 풀 리퀘스트, 공개 저장소, 올해 기여 수" />
</picture>

[포트폴리오](https://parkjinsu.com) &nbsp; / &nbsp; [이력서](https://parkjinsu.com/resume.html) &nbsp; / &nbsp; [jinsu.build@gmail.com](mailto:jinsu.build@gmail.com)

[Apple의 coremltools에 보낸 수정도 병합됐습니다.](https://github.com/apple/coremltools/pull/2736) `layer_norm`의 beta shape 검증 버그를 고치고 회귀 테스트를 수정했습니다.

## ReelTime

<a href="https://apps.apple.com/kr/app/id6827067507"><img src="./assets/pixel/reeltime-dark.svg#gh-dark-mode-only" width="100%" alt="ReelTime 픽셀 그림. 남은 집중 시간이 흐르는 스크린, 찢는 선이 있는 티켓, 한 자리만 불 켜진 좌석 줄" /></a><a href="https://apps.apple.com/kr/app/id6827067507"><img src="./assets/pixel/reeltime-light.svg#gh-light-mode-only" width="100%" alt="ReelTime 픽셀 그림. 남은 집중 시간이 흐르는 스크린, 찢는 선이 있는 티켓, 한 자리만 불 켜진 좌석 줄" /></a>

영화를 고르면 그 영화의 상영시간이 집중 시간이 됩니다. 좌석을 고르고 티켓을 찢으면, 열어 두기로 한 앱 말고는 엔딩 크레딧까지 스크린 타임으로 잠깁니다.

혼자 설계하고 개발해 출시한 아이폰 앱입니다. 2026년 11월부터 App Store에 올라가 있습니다.

상영시간은 한국영상자료원(KMDb) 자료를 씁니다. 남은 시간은 잠금 화면, 다이내믹 아일랜드, 스탠바이에 표시됩니다. 계정이 없고 기록은 아이폰에만 남습니다.

`Swift` `SwiftUI` `스크린 타임 API` `라이브 액티비티`

[App Store](https://apps.apple.com/kr/app/id6827067507) &nbsp; 코드는 비공개입니다.

<a href="https://apps.apple.com/kr/app/id6827067507"><img src="./assets/cutaway/reeltime.png" width="100%" alt="ReelTime 화면 다섯 장. 포스터가 걸린 로비, 좌석 선택, 찢는 선이 그려진 티켓, 상영 중 남은 시간, 티켓북" /></a>

## 썸스탭

<a href="https://github.com/1jsjs/thumbstap"><img src="./assets/pixel/thumbstap-dark.svg#gh-dark-mode-only" width="100%" alt="썸스탭 픽셀 그림. 트랙패드에 닿은 엄지 자국이 앱 목록을 엽니다" /></a><a href="https://github.com/1jsjs/thumbstap"><img src="./assets/pixel/thumbstap-light.svg#gh-light-mode-only" width="100%" alt="썸스탭 픽셀 그림. 트랙패드에 닿은 엄지 자국이 앱 목록을 엽니다" /></a>

트랙패드를 엄지로 두 번 탭하면 앱 목록이 열립니다. 혼자 설계하고 개발해 공개한 macOS 앱입니다.

손가락이 닿은 면의 형태로 엄지를 구분합니다. 사용자에 맞게 보정할 수 있고, SwiftUI로 만든 앱 목록에서 검색과 배치 변경이 가능합니다.

`Swift` `SwiftUI` `Homebrew` &nbsp; MIT 라이선스 오픈소스

[제스처 판별](https://github.com/1jsjs/thumbstap/blob/178c9c6/Sources/Thumbstap/Thumbstap.swift) · [사용자 보정](https://github.com/1jsjs/thumbstap/blob/178c9c6/Sources/Thumbstap/Calibration.swift) · [앱 목록](https://github.com/1jsjs/thumbstap/blob/178c9c6/Sources/ThumbstapApp/AppGridView.swift) · [설치 안내](https://github.com/1jsjs/thumbstap#install)

## 소비 재판소

<a href="https://github.com/1jsjs/sobi-tribunal"><img src="./assets/pixel/sobi-dark.svg#gh-dark-mode-only" width="100%" alt="소비 재판소 픽셀 그림. 판사석의 돼지 판사와 의사봉, 영수증, 도장 찍힌 판결문" /></a><a href="https://github.com/1jsjs/sobi-tribunal"><img src="./assets/pixel/sobi-light.svg#gh-light-mode-only" width="100%" alt="소비 재판소 픽셀 그림. 판사석의 돼지 판사와 의사봉, 영수증, 도장 찍힌 판결문" /></a>

돼지 판사가 내 소비를 심문합니다. 소비 사진을 올리고 질문에 답하면, 판결을 통해 소비 습관을 돌아볼 수 있습니다.

5인 팀으로 해커톤에 참가했습니다. 기획과 인프라 구축을 맡았고, v1과 v2 코드는 모두 제가 작성했습니다. 판정은 규칙으로 처리하고, 설명은 LLM으로 생성합니다.

`FastAPI` `SQLite` `Amazon Bedrock` `EC2 / S3`

호남권 SW중심대학 LLM 해커톤 장려상.

[판정 로직](https://github.com/1jsjs/sobi-tribunal/blob/c25efc3/services/verdict_service.py) · [모델 연동](https://github.com/1jsjs/sobi-tribunal/blob/c25efc3/services/llm_service.py) · [상세 보기](https://parkjinsu.com/portfolio.html#sobi)

## 스픽업

<a href="https://github.com/eecczz/speech-coach"><img src="./assets/pixel/speakup-dark.svg#gh-dark-mode-only" width="100%" alt="스픽업 픽셀 그림. 한 구간이 표시된 음성 파형이 코칭 메모와 다시 보기 화면으로 이어집니다" /></a><a href="https://github.com/eecczz/speech-coach"><img src="./assets/pixel/speakup-light.svg#gh-light-mode-only" width="100%" alt="스픽업 픽셀 그림. 한 구간이 표시된 음성 파형이 코칭 메모와 다시 보기 화면으로 이어집니다" /></a>

피드백을 받은 장면을 녹화 영상에서 다시 확인할 수 있는 말하기 코칭 서비스입니다.

3인 팀에서 STT/LLM 연동과 코칭 엔진을 담당했습니다. 리포트 다시 보기와 MP4 내보내기 기능도 만들었습니다.

`음성 API` `LLM 연동` `TypeScript`

JBNU AI·SW 경진대회 SW부문 동상.

[코칭 엔진](https://github.com/eecczz/speech-coach/blob/007b080/apps/web/src/realtime-coaching.ts) · [다시 보기·내보내기](https://github.com/eecczz/speech-coach/blob/007b080/apps/web/src/report-page.ts) · [상세 보기](https://parkjinsu.com/portfolio.html#speakup)

## 비스프레소

<a href="https://github.com/Me1e/jbnu_capstone_vispresso"><img src="./assets/pixel/vispresso-dark.svg#gh-dark-mode-only" width="100%" alt="비스프레소 픽셀 그림. 원본 미리 보기 아래에 선택한 구간과 시작·끝 손잡이, 재생 위치가 있는 타임라인" /></a><a href="https://github.com/Me1e/jbnu_capstone_vispresso"><img src="./assets/pixel/vispresso-light.svg#gh-light-mode-only" width="100%" alt="비스프레소 픽셀 그림. 원본 미리 보기 아래에 선택한 구간과 시작·끝 손잡이, 재생 위치가 있는 타임라인" /></a>

전주MBC 산학 프로젝트로 만든 영상 편집 도구입니다. AI가 추천한 구간을 편집자가 확인하고 조정할 수 있습니다.

4인 팀에서 프론트엔드를 맡았습니다. 추천 결과를 검수하는 데 필요한 원본 영상 미리보기, 타임라인, 시작·종료 지점 편집 기능을 만들었습니다.

`TypeScript` `영상 인터페이스` `타임라인 편집`

SW캡스톤디자인 경진대회 우수상.

[검수 화면](https://github.com/Me1e/jbnu_capstone_vispresso/blob/9a8ae50/src/components/job-space/segment-review-v2.tsx) · [타임라인 조작](https://github.com/Me1e/jbnu_capstone_vispresso/blob/9a8ae50/src/lib/editor-timeline.ts) · [상세 보기](https://parkjinsu.com/portfolio.html#vispresso)

<sub>픽셀 그림은 각 프로젝트의 화면을 바탕으로 이 페이지용으로 그렸고, 방과 숫자는 이 저장소의 GitHub Action이 하루 몇 번 다시 그립니다. ReelTime 화면은 실제 앱 화면입니다. 구현은 코드 링크에서 확인할 수 있습니다.</sub>

## 사용하는 기술

프론트엔드: React, Next.js, TypeScript, SwiftUI<br/>
백엔드: Python, FastAPI, Node.js, SQLite<br/>
AI API와 배포: OpenAI, Gemini, Amazon Bedrock, EC2, S3, Docker

<details>
<summary>최근에 공부한 것</summary>

2026년 8월부터 10월까지 퓨리오사 AI 에이전트 스쿨에서 머신러닝 기초와 LLM, RAG를 공부했습니다. 수업 실습 코드는 [furiosa-practice](https://github.com/1jsjs/furiosa-practice)에 있습니다.

전북대학교 학생이며 현재는 휴학 중입니다.

</details>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/pixel/activity-light.svg" />
  <img src="./assets/pixel/activity-dark.svg" width="100%" alt="최근 26주 기여 기록, 현재·최장 연속 기록, 올해 합계" />
</picture>

---

AI 서비스 개발이나 풀스택 인턴 자리를 찾고 있습니다.

[연락하기](mailto:jinsu.build@gmail.com) &nbsp; / &nbsp; [이력서 보기](https://parkjinsu.com/resume.html)
