<a href="https://github.com/phoenixshubham07">
  <img src="assets/header.svg?v=50550573" width="100%" alt="Shubham Barik. I build what people only imagine. Now shipping interactive episodes on starza.live, AI video tools at supermaya.ai, and Kiln, a 3D engine for AI agents." />
</a>

<p align="center">
  <a href="https://shubhambarik.com"><img src="https://img.shields.io/badge/Web-shubhambarik.com-ECEFF5?style=flat-square&labelColor=0E121B" alt="shubhambarik.com" /></a>
  <a href="https://www.linkedin.com/in/shubham-barik/"><img src="https://img.shields.io/badge/LinkedIn-shubham--barik-00E5F2?style=flat-square&logo=linkedin&logoColor=white&labelColor=0E121B" alt="LinkedIn" /></a>
  <a href="mailto:shubhambarik2006@gmail.com"><img src="https://img.shields.io/badge/Email-shubhambarik2006%40gmail.com-FF5A1F?style=flat-square&logo=gmail&logoColor=white&labelColor=0E121B" alt="Email: shubhambarik2006@gmail.com" /></a>
</p>

<p align="center">
  <a href="https://syntrox.io"><img src="https://img.shields.io/badge/Worked_on-syntrox.io-3B82F6?style=flat-square&labelColor=0E121B" alt="Worked on syntrox.io" /></a>
  <a href="https://app.supermaya.ai"><img src="https://img.shields.io/badge/app.supermaya.ai-C063F5?style=flat-square" alt="app.supermaya.ai" /></a>
  <a href="https://starza.live"><img src="https://img.shields.io/badge/starza.live-FFB547?style=flat-square" alt="starza.live" /></a>
</p>

I'm Shubham, an engineer in Pune. I work at [Supermaya](https://supermaya.ai), an AI drama and world studio, and on [Starza](https://starza.live), its streaming app where viewers play inside the episode. Since July 2026 I've merged 466 pull requests there, and I'm the top committer on the backend, the web app and Starza. I'm also a founding engineer at [Syntrox](https://syntrox.io), where I fine-tune its judge model and work on the backend and frontend, and I founded [AlgoClash](https://algoclash.com), real-time 1v1 coding battles. On the side I build engines and games. Next up: open source contributions in 2027.

<img src="assets/numbers.svg?v=564260e3" width="100%" alt="466 merged PRs at Supermaya since July 2026, and 1,486 commits across its 3 main repos." />

## Work

<a href="https://supermaya.ai">
  <img src="assets/supermaya.svg?v=275164e2" width="100%" alt="Supermaya. Engineer, July 2026 to now. Starza web, Starza Android, Worlds and Adaptations." />
</a>

**[Starza](https://starza.live)**, the viewer app. I wrote 259 of its 359 commits.
- An interactive player where choices change the cut, games are played inside the scene, and AI characters chat with each viewer and remember them across devices. Next.js and FastAPI on AWS, shipped by GitHub Actions.
- Creator and show video on S3 and CloudFront, with HLS playlists cached at the edge.
- Built the Android app on my own: native Kotlin, Jetpack Compose and Media3 ExoPlayer, no WebView. 24 shows and 105 episodes stream as adaptive HLS, and the app updates itself.

**Worlds** turns creators' own footage into interactive episodes. I wrote 136 of its 145 backend commits.
- Upload episodes or a whole film of up to 2 h 15 min. An agent proposes where to split it and places choices, timed moments and playable scenes.
- Creators edit by asking in a chat dock, with undo and redo, preview on their phone, then publish to Starza. Drafts and live versions stay separate.
- Uploads go in 4 MB pieces that resume. A 69 MB episode got through on a ~70 KB/s line.

**Adaptations** re-renders an existing film, shot by shot, in a new look, era or genre. I led the build.
- AI lists the people, places and props in every shot. A look test is approved before any video renders, and finished shots are stitched back frame-exact under the original sound.
- If a video provider goes down, the same model runs through a backup provider. Every paid call is metered against daily caps.

**Platform**: deploys no longer kill running video generations. Workers finish their jobs first, and the new build starts beside the live one before the swap.

`Python` `FastAPI` `Celery` `Redis` `PostgreSQL` `Next.js` `TypeScript` `Kotlin` `Jetpack Compose` `AWS` `Docker` `Claude` `fal`

<br />

<a href="https://syntrox.io">
  <img src="assets/syntrox.svg?v=feb2f790" width="100%" alt="Syntrox. Founding engineer across backend, fine-tuning and frontend, 2026 to now. Runtime guardrails for AI agents." />
</a>

**Fine-tuning.** I fine-tune Nucleus, the judge model behind Syntrox: Qwen3-4B with one QLoRA adapter per industry, trained with Unsloth.
- The AML and industrial adapters pass the ship gate. Cohen's kappa against held-out labels went from 0.70 to 0.82 and from 0.67 to 0.92.
- Fixed the training-data generator across all five industries, and wrote the step that merges adapters into the weights after Ollama dropped LoRA adapter support.

**Backend.** I work on the Nucleus judge server and the platform around it. I closed a prompt-injection hole in the judge, built the OT-security demo pack, and brought up the full Docker stack.

**Frontend.** I built the Voice Guard console, redesigned the AgentEval demo console, and made the live 3D telemetry scene on [syntrox.io](https://syntrox.io) in React Three Fiber, with its 900 KB WebGL bundle kept off the first load.

`Python` `FastAPI` `Qwen3` `Unsloth` `QLoRA` `Ollama` `Docker` `React` `Three.js` `React Three Fiber`

<br />

<a href="https://algoclash.com">
  <img src="assets/algoclash.svg?v=767a7dec" width="100%" alt="AlgoClash, my own startup. Founder, 2026. Real-time 1v1 coding battles: match engine, code judge, ghost cursors and tournaments." />
</a>

**[AlgoClash](https://algoclash.com)** is my own startup: two coders, one problem, one clock. I built it end to end, from the brand and its cyberpunk UI kit to the match engine and the judge.
- **Match engine.** 1v1 matchmaking and game rooms over Socket.io, on an Express backend with Supabase Postgres.
- **Code judge.** Submissions in C++, Java and Python run sandboxed on Piston and get deterministic verdicts, against a bank of 40 verified blitz problems.
- **Ghost cursors.** Your rival's cursor streams to your screen at 18 Hz, so a remote match feels face to face.
- **Tournaments.** Single-elimination brackets run by PostgreSQL stored procedures, with reconnect windows for dropped players.

`React` `Node.js` `Express` `Socket.io` `PostgreSQL` `Supabase` `Piston`

## Things I've built

<img src="assets/project-kiln.svg?v=9da60a1a" width="100%" alt="Kiln (Rust, private): a 3D engine AI agents can drive. A living room rendered by Kiln, next to the script lines that placed the sofa, lamp and mug. 8.9 MB binary, 5 ms previews, MCP server." />

<p align="center">
  <a href="https://github.com/phoenixshubham07/precedent"><img src="assets/project-precedent.svg?v=9b8ebaca" width="49%" alt="Precedent (Python, INNOVEDAM 2026): organizational memory. 900/900 eval, 0 leaks, Postgres row-level security." /></a>
  <a href="https://github.com/phoenixshubham07/Ingredio_ai"><img src="assets/project-ingredio.svg?v=13239292" width="49%" alt="Ingredio (TypeScript, HACKWARTS): an offline food label scanner." /></a>
</p>

## Stack

<p align="center">
  <img src="assets/stack.svg?v=69aac343" width="70%" alt="TypeScript, Python, Rust, Kotlin, React, Next.js, Node.js, FastAPI, PostgreSQL, Redis, Docker, AWS, Three.js, Tailwind CSS, GitHub Actions, Linux" />
</p>

## Activity

<img src="https://raw.githubusercontent.com/phoenixshubham07/phoenixshubham07/output/activity.svg" width="100%" alt="My GitHub contributions over the last 12 months, private repositories included: the total, current and longest streaks, best day, contributions per 7 days with the start at Supermaya marked, and the average per weekday. Redrawn daily." />

<p align="center"><sub>The art on this page is generated by <a href="tools/build.py">tools/build.py</a>. The activity chart is redrawn daily from the contribution calendar by <a href="tools/activity.py">tools/activity.py</a>.</sub></p>
