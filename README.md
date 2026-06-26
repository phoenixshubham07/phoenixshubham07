# Welcome to my GitHub Profile!

<div align="center">
  <!-- PHOENIX // SHUBHAM BARIK Live Cyberpunk Header -->
  <img src="./header.svg" width="100%" alt="PHOENIX // SHUBHAM BARIK Banner" />
</div>

<br/>

<div align="center">
  <p><strong>Frontend Developer &amp; Designer</strong> focused on crafting immersive, highly interactive web experiences and robust systems. Passionate about bridging creative motion design with clean, high-performance software engineering.</p>
</div>

---

## ⚡ Current Ventures &amp; Highlights

Here are the primary startups I am currently building and engineering. Click on the brand marks to view the repositories or sites!

<table width="100%" border="0" cellpadding="10" cellspacing="0">
  <tr>
    <td width="50%" align="center" valign="top" style="border: 1px solid rgba(255,255,255,0.05); border-radius: 12px; background: rgba(15,23,42,0.15); padding: 15px;">
      <!-- AlgoClash SVG Wordmark Card -->
      <a href="https://github.com/phoenixshubham07/algoClash">
        <img src="./algoclash.svg" width="100%" alt="AlgoClash Logo" />
      </a>
    </td>
    <td width="50%" align="center" valign="top" style="border: 1px solid rgba(255,255,255,0.05); border-radius: 12px; background: rgba(15,23,42,0.15); padding: 15px;">
      <!-- Syntrox SVG Wordmark Card -->
      <a href="https://github.com/phoenixshubham07">
        <img src="./syntrox.svg" width="100%" alt="Syntrox Logo" />
      </a>
    </td>
  </tr>
</table>

<br/>

### ⚔️ AlgoClash `(Jan 2026 - Present)`
**Founder, Full-Stack Engineer &amp; Design Lead**
*Real-time 1v1 competitive coding combat arena built with React, Node.js, Socket.io, PostgreSQL, and Redis.*
- **Brand &amp; System Identity**: Designed and built the complete visual identity and tokenized cyberpunk UI component library from scratch.
- **Match Engine**: Architected a low-latency 1v1 matchmaking and game orchestration system utilizing **Socket.io** rooms and **Redis Pub/Sub** for horizontal scalability.
- **Distributed Code Judge**: Built a robust sandboxed code evaluation judge powered by **Piston** to run and grade C++, Java, and Python submissions with deterministic verdicts.
- **Ghost Cursor Streaming**: Engineered an interactive cursor presence stream broadcasting opponent cursor positions at 18 Hz over WebSocket connections to make remote matchups feel face-to-face.
- **Auto-Seeding Tournaments**: Programmed a single-elimination tournament system driven by optimized **PostgreSQL stored procedures (RPC)**, incorporating reconnect windows and telemetry.

### 🌐 Syntrox.io / Centrax.io `(Mar 2026 - Present)`
**Frontend Developer &amp; Designer**
*High-performance real-time 3D telemetry visualization and data inspection system built with React, Three.js, and Framer Motion.*
- **System Graphics**: Crafted the company's brand identity, including hand-coded SVG graphics with programmatically generated hexagonal geometry and a unified motion design system.
- **Deferred Architecture**: Engineered route-level code splitting and manual vendor chunking using **React.lazy/Suspense** to keep a heavy 900 KB WebGL bundle completely out of the initial critical loading path.
- **Render Pipeline Optimization**: Optimized the **Three.js / React Three Fiber** render loop by gating drawing on viewport visibility, capping pixel-ratio on high-DPI screens, and switching to demand-driven frame rendering.
- **3D Telemetry Visualizer**: Developed an interactive real-time telemetry component rendering five concurrent streaming AI data feeds using GPU-instanced meshes rising through a central vector governance shield.

---

## 🛠️ Technical Arsenal

A curated collection of languages, frameworks, systems, and intelligence engines I deploy.

| Category | Technologies |
| :--- | :--- |
| **Programming Languages** | ![C++](https://img.shields.io/badge/C++-0B0F19?style=for-the-badge&logo=cplusplus&logoColor=FF3B30) ![TypeScript](https://img.shields.io/badge/TypeScript-0B0F19?style=for-the-badge&logo=typescript&logoColor=00F2FE) ![JavaScript](https://img.shields.io/badge/JavaScript-0B0F19?style=for-the-badge&logo=javascript&logoColor=00F2FE) ![Python](https://img.shields.io/badge/Python-0B0F19?style=for-the-badge&logo=python&logoColor=FF3B30) ![SQL](https://img.shields.io/badge/SQL-0B0F19?style=for-the-badge&logo=postgresql&logoColor=FF3B30) |
| **Interactive &amp; Motion** | ![React](https://img.shields.io/badge/React-0B0F19?style=for-the-badge&logo=react&logoColor=00F2FE) ![Next.js](https://img.shields.io/badge/Next.js-0B0F19?style=for-the-badge&logo=nextdotjs&logoColor=FFFFFF) ![Three.js](https://img.shields.io/badge/Three.js-0B0F19?style=for-the-badge&logo=threedotjs&logoColor=00F2FE) ![Framer Motion](https://img.shields.io/badge/Framer_Motion-0B0F19?style=for-the-badge&logo=framer&logoColor=00F2FE) ![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-0B0F19?style=for-the-badge&logo=tailwindcss&logoColor=00F2FE) |
| **Systems &amp; Real-Time** | ![Node.js](https://img.shields.io/badge/Node.js-0B0F19?style=for-the-badge&logo=nodedotjs&logoColor=FF3B30) ![Socket.io](https://img.shields.io/badge/Socket.io-0B0F19?style=for-the-badge&logo=socketdotio&logoColor=FF3B30) ![Redis](https://img.shields.io/badge/Redis-0B0F19?style=for-the-badge&logo=redis&logoColor=FF3B30) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-0B0F19?style=for-the-badge&logo=postgresql&logoColor=FF3B30) ![Docker](https://img.shields.io/badge/Docker-0B0F19?style=for-the-badge&logo=docker&logoColor=FFFFFF) |
| **Intelligence &amp; AI** | ![Transformers](https://img.shields.io/badge/Transformers.js-0B0F19?style=for-the-badge&logo=huggingface&logoColor=FFFFFF) ![ONNX](https://img.shields.io/badge/ONNX-0B0F19?style=for-the-badge&logo=onnx&logoColor=FFFFFF) ![Gemini](https://img.shields.io/badge/Gemini_API-0B0F19?style=for-the-badge&logo=googlegemini&logoColor=FFFFFF) |

---

## 🔬 Deep-Dive Project

### 🩺 **[Ingredio](https://github.com/phoenixshubham07/Ingredio)** (Personal Project • AI/ML)
*An offline-first, high-performance intelligent food safety scanner analyzing barcode scans and photos locally.*
- **Cascade Architecture**: Built a hybrid 5-stage analysis cascade (deterministic rule engine → MiniLM RAG → DeBERTa zero-shot classification → Groq LLaMA-3 refinement) that escalates to cloud inference only when local models fall below confidence thresholds, optimizing latency and API cost.
- **On-Device Vector Search**: Engineered a zero-network RAG search layer running entirely on-device using **Transformers.js** and 384-dimensional MiniLM embeddings with cosine similarity over L2-normalized vectors.
- **Barcode Resolution &amp; OCR**: Designed a 4-tier barcode resolution caching pipeline integrated with Firestore and **Gemini 2.5 Flash** multilingual OCR for highly reliable product scans.

---

## 📈 GitHub Intel

<div align="center">
  <table border="0" cellpadding="0" cellspacing="0">
    <tr>
      <td align="center" valign="middle">
        <img src="https://github-readme-stats.vercel.app/api?username=phoenixshubham07&amp;show_icons=true&amp;theme=radical&amp;bg_color=030712&amp;title_color=00F2FE&amp;text_color=ffffff&amp;icon_color=FF3B30&amp;border_color=1e293b&amp;hide_border=false" alt="Shubham's GitHub Stats" />
      </td>
      <td align="center" valign="middle">
        <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=phoenixshubham07&amp;layout=compact&amp;theme=radical&amp;bg_color=030712&amp;title_color=00F2FE&amp;text_color=ffffff&amp;icon_color=FF3B30&amp;border_color=1e293b&amp;hide_border=false" alt="Top Languages" />
      </td>
    </tr>
    <tr>
      <td colspan="2" align="center" valign="middle">
        <br/>
        <img src="https://github-readme-streak-stats.herokuapp.com/?user=phoenixshubham07&amp;theme=black-luminous&amp;background=030712&amp;fire=FF3B30&amp;ring=00F2FE&amp;stroke=1e293b&amp;currStreakNum=ffffff&amp;sideNums=ffffff&amp;sideLabels=64748b&amp;currStreakLabel=00F2FE" alt="GitHub Streak" />
      </td>
    </tr>
  </table>
</div>

---

## 📬 Connect With Me

<div align="center">
  <a href="https://linkedin.com/in/shubhambarik" target="_blank">
    <img src="https://img.shields.io/badge/LinkedIn-0B0F19?style=for-the-badge&amp;logo=linkedin&amp;logoColor=00F2FE" alt="LinkedIn" />
  </a>
  &nbsp;&nbsp;
  <a href="mailto:shubhambarik2006@gmail.com" target="_blank">
    <img src="https://img.shields.io/badge/Email-0B0F19?style=for-the-badge&amp;logo=gmail&amp;logoColor=FF3B30" alt="Email" />
  </a>
  &nbsp;&nbsp;
  <a href="https://github.com/phoenixshubham07" target="_blank">
    <img src="https://img.shields.io/badge/GitHub-0B0F19?style=for-the-badge&amp;logo=github&amp;logoColor=FFFFFF" alt="GitHub" />
  </a>
</div>

<br/>

<div align="center">
  <sub>Designed with ❤️ and 🤖 using custom vector rendering systems.</sub>
</div>
