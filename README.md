<p align="right"><strong>English</strong> &nbsp; / &nbsp; <a href="./README.ko.md">한국어</a></p>

<a href="https://parkjinsu.com"><picture>
  <source media="(prefers-color-scheme: light)" srcset="https://www.gitskins.com/api/section/pixel-room?username=1jsjs&mode=light&v=2026-12-04" />
  <img src="https://www.gitskins.com/api/section/pixel-room?username=1jsjs&mode=dark&v=2026-12-04" width="100%" alt="Jinsu Park's pixel studio: a desk, a monitor scrolling recent commits, a window, a bookshelf and a cat." />
</picture></a>

<sub>The window shows the weather in South Korea right now. The monitor scrolls my latest commits, and the shelf holds a book for each language I write.</sub>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://www.gitskins.com/api/section/studio-about?username=1jsjs&mode=light&v=2026-12-04" />
  <img src="https://www.gitskins.com/api/section/studio-about?username=1jsjs&mode=dark&v=2026-12-04" width="100%" alt="About Jinsu Park: web apps and apps for iPhone and Mac" />
</picture>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://www.gitskins.com/api/section/pixel-hud?username=1jsjs&mode=light&v=2026-12-04" />
  <img src="https://www.gitskins.com/api/section/pixel-hud?username=1jsjs&mode=dark&v=2026-12-04" width="100%" alt="Commits, pull requests, stars and best streak" />
</picture>

[Portfolio](https://parkjinsu.com) &nbsp; / &nbsp; [Resume](https://parkjinsu.com/resume.html) &nbsp; / &nbsp; [jinsu.build@gmail.com](mailto:jinsu.build@gmail.com)

I also contributed a [merged fix to Apple’s coremltools](https://github.com/apple/coremltools/pull/2736): correcting `layer_norm` beta shape validation and updating the regression test.

## ReelTime

<a href="https://apps.apple.com/app/id6827067507"><picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/pixel/reeltime-light.svg" />
  <img src="./assets/pixel/reeltime-dark.svg" width="100%" alt="ReelTime pixel scene: a cinema screen counting down a focus session, a ticket with a tear line and a row of seats with one lit" />
</picture></a>

Pick a film and its running time becomes your focus session. You choose a seat and tear your ticket, and Screen Time holds the apps you didn't keep open until the credits roll.

I designed, built, and released this iPhone app on my own. It has been on the App Store since November 2026.

Running times come from the Korean Film Archive (KMDb). The countdown shows on the Lock Screen, in the Dynamic Island, and in StandBy. There is no account, and what you record stays on the phone.

`Swift` `SwiftUI` `Screen Time API` `Live Activities`

[App Store](https://apps.apple.com/app/id6827067507) &nbsp; The source is private.

<a href="https://apps.apple.com/app/id6827067507"><img src="./assets/cutaway/reeltime.png" width="100%" alt="Five ReelTime screens: the lobby with a film print, the seat map, a ticket with a tear line, the countdown during a session and the ticket book" /></a>

## Thumbstap

<a href="https://github.com/1jsjs/thumbstap"><picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/pixel/thumbstap-light.svg" />
  <img src="./assets/pixel/thumbstap-dark.svg" width="100%" alt="Thumbstap pixel scene: a thumb contact on a trackpad opens a grid of apps" />
</picture></a>

Double-tap your thumb on the trackpad to open an app grid. I designed, built, and released this macOS app on my own.

The gesture detector uses the shape of the touch contact to distinguish a thumb from a fingertip. Calibration adjusts it for the user; the SwiftUI launcher provides search and app arrangement.

`Swift` `SwiftUI` `Homebrew` &nbsp; Open source, MIT

[Gesture detection](https://github.com/1jsjs/thumbstap/blob/178c9c6/Sources/Thumbstap/Thumbstap.swift) · [Calibration](https://github.com/1jsjs/thumbstap/blob/178c9c6/Sources/Thumbstap/Calibration.swift) · [App grid](https://github.com/1jsjs/thumbstap/blob/178c9c6/Sources/ThumbstapApp/AppGridView.swift) · [Install](https://github.com/1jsjs/thumbstap#install)

## Sobi Tribunal

<a href="https://github.com/1jsjs/sobi-tribunal"><picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/pixel/sobi-light.svg" />
  <img src="./assets/pixel/sobi-dark.svg" width="100%" alt="Sobi Tribunal pixel scene: a pig judge at the bench with a gavel, a receipt and a sealed verdict" />
</picture></a>

A pig judge questions your purchases. You submit a photo, answer questions, and get a verdict to help you reflect on your spending.

We entered the hackathon as a team of five. I planned the product, set up the infrastructure, and wrote all of v1 and v2. Rules determine the verdict; an LLM writes the explanation.

`FastAPI` `SQLite` `Amazon Bedrock` `EC2 / S3`

Encouragement Award, Honam LLM Hackathon.

[Verdict logic](https://github.com/1jsjs/sobi-tribunal/blob/c25efc3/services/verdict_service.py) · [Model integration](https://github.com/1jsjs/sobi-tribunal/blob/c25efc3/services/llm_service.py) · [Project details](https://parkjinsu.com/portfolio.html#sobi)

## SpeakUp

<a href="https://github.com/eecczz/speech-coach"><picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/pixel/speakup-light.svg" />
  <img src="./assets/pixel/speakup-dark.svg" width="100%" alt="SpeakUp pixel scene: a speech waveform with one stretch marked, linked to a coaching note and a replay viewer" />
</picture></a>

A speaking coach that connects feedback to the recording, so you can go back and hear the moment being discussed.

On this team of three, I built the STT/LLM integration and coaching engine. I also added report replay and MP4 export.

`Speech APIs` `LLM integration` `TypeScript`

Bronze Award, JBNU AI & SW Competition, software division.

[Coaching engine](https://github.com/eecczz/speech-coach/blob/007b080/apps/web/src/realtime-coaching.ts) · [Replay and export](https://github.com/eecczz/speech-coach/blob/007b080/apps/web/src/report-page.ts) · [Project details](https://parkjinsu.com/portfolio.html#speakup)

## Vispresso

<a href="https://github.com/Me1e/jbnu_capstone_vispresso"><picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/pixel/vispresso-light.svg" />
  <img src="./assets/pixel/vispresso-dark.svg" width="100%" alt="Vispresso pixel scene: a source preview above a timeline with a selected clip, in and out handles and a playhead" />
</picture></a>

A video-editing tool developed with Jeonju MBC. It lets an editor review and adjust AI-suggested clips.

I handled the frontend on a team of four. I built the source preview, timeline, and in/out editing controls used to check those suggestions.

`TypeScript` `Video interfaces` `Timeline editing`

Excellence Award, Software Capstone Design Competition.

[Review workbench](https://github.com/Me1e/jbnu_capstone_vispresso/blob/9a8ae50/src/components/job-space/segment-review-v2.tsx) · [Timeline controls](https://github.com/Me1e/jbnu_capstone_vispresso/blob/9a8ae50/src/lib/editor-timeline.ts) · [Project details](https://parkjinsu.com/portfolio.html#vispresso)

<sub>The pixel scenes are drawn for this page from each project’s interface. The ReelTime screens are screenshots from the app. The source links show the implementation.</sub>

## Tools I use

Frontend: React, Next.js, TypeScript, SwiftUI<br/>
Backend: Python, FastAPI, Node.js, SQLite<br/>
AI APIs and deployment: OpenAI, Gemini, Amazon Bedrock, EC2, S3, Docker

<details>
<summary>What I recently studied</summary>

From August to October 2026, I studied machine learning fundamentals, LLMs, and RAG at Furiosa AI Agent School. My practice code is in [furiosa-practice](https://github.com/1jsjs/furiosa-practice).

I'm a Jeonbuk National University student, currently on leave.

</details>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://www.gitskins.com/api/section/studio-log?username=1jsjs&mode=light&v=2026-12-04" />
  <img src="https://www.gitskins.com/api/section/studio-log?username=1jsjs&mode=dark&v=2026-12-04" width="100%" alt="The last 26 weeks of contributions, the streak and the year" />
</picture>

---

I'm looking for an internship in AI application development or full-stack engineering.

[Email me](mailto:jinsu.build@gmail.com) &nbsp; / &nbsp; [View résumé](https://parkjinsu.com/resume.html)

<sub>The room, the About card, the stats and the activity log are Pixel Studio, made with <a href="https://www.gitskins.com/github-profile-readme-generator?utm_source=github_readme&amp;utm_medium=readme&amp;utm_campaign=footer&amp;utm_content=1jsjs">GitSkins</a>.</sub>
