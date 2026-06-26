# Welcome to my GitHub Profile!

<div align="center">
  <!-- PHOENIX // SHUBHAM BARIK Live Cyberpunk Header -->
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 220" width="100%" style="display: block; margin: auto;">
    <defs>
      <!-- Glow filters -->
      <filter id="neon-cyan-glow" x="-20%" y="-20%" width="140%" height="140%">
        <feGaussianBlur stdDeviation="6" result="blur" />
        <feMerge>
          <feMergeNode in="blur" />
          <feMergeNode in="SourceGraphic" />
        </feMerge>
      </filter>
      <filter id="neon-red-glow" x="-20%" y="-20%" width="140%" height="140%">
        <feGaussianBlur stdDeviation="6" result="blur" />
        <feMerge>
          <feMergeNode in="blur" />
          <feMergeNode in="SourceGraphic" />
        </feMerge>
      </filter>
      <style>
        @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;700;900&amp;family=JetBrains+Mono:wght@300;700&amp;display=swap');
        .font-space {
          font-family: 'Space Grotesk', -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }
        .font-mono {
          font-family: 'JetBrains Mono', monospace;
        }
        .glow-cyan {
          filter: url(#neon-cyan-glow);
          fill: #00F2FE;
        }
        .glow-red {
          filter: url(#neon-red-glow);
          fill: #FF3B30;
        }
        .text-white {
          fill: #FFFFFF;
        }
        .text-muted {
          fill: #64748b;
        }
        
        /* Micro-animations */
        @keyframes pulse-cyan {
          0%, 100% { filter: drop-shadow(0 0 5px rgba(0, 242, 254, 0.5)); opacity: 0.9; }
          50% { filter: drop-shadow(0 0 15px rgba(0, 242, 254, 0.9)); opacity: 1; }
        }
        @keyframes pulse-red {
          0%, 100% { filter: drop-shadow(0 0 5px rgba(255, 59, 48, 0.5)); opacity: 0.9; }
          50% { filter: drop-shadow(0 0 15px rgba(255, 59, 48, 0.9)); opacity: 1; }
        }
        @keyframes glitch-text {
          0%, 95%, 100% { transform: none; filter: none; }
          96% { transform: skewX(-6deg) scaleY(0.95) translateX(-1px); filter: drop-shadow(2px 0 0 #00F2FE) drop-shadow(-2px 0 0 #FF3B30); }
          97% { transform: skewX(8deg) scaleX(1.02) translateX(1px); filter: drop-shadow(-2px 0 0 #00F2FE) drop-shadow(2px 0 0 #FF3B30); }
          98% { transform: none; filter: none; }
        }
        
        .animate-cyan {
          animation: pulse-cyan 3s infinite ease-in-out;
        }
        .animate-red {
          animation: pulse-red 4s infinite ease-in-out;
        }
        .animate-glitch {
          animation: glitch-text 5s infinite;
        }
        
        .grid-lines {
          stroke: rgba(255, 255, 255, 0.02);
          stroke-width: 1;
        }
        .hud-line {
          stroke: rgba(0, 242, 254, 0.15);
          stroke-width: 1;
        }
        .hud-corner {
          stroke: #00F2FE;
          stroke-width: 2;
          fill: none;
        }
      </style>
    </defs>

    <!-- Background Card -->
    <rect width="100%" height="100%" rx="16" fill="#030712" />
    
    <!-- Subtle tech grid overlay -->
    <g class="grid-lines">
      <!-- Vertical grid lines -->
      <line x1="40" y1="0" x2="40" y2="220" />
      <line x1="80" y1="0" x2="80" y2="220" />
      <line x1="120" y1="0" x2="120" y2="220" />
      <line x1="160" y1="0" x2="160" y2="220" />
      <line x1="200" y1="0" x2="200" y2="220" />
      <line x1="240" y1="0" x2="240" y2="220" />
      <line x1="280" y1="0" x2="280" y2="220" />
      <line x1="320" y1="0" x2="320" y2="220" />
      <line x1="360" y1="0" x2="360" y2="220" />
      <line x1="400" y1="0" x2="400" y2="220" />
      <line x1="440" y1="0" x2="440" y2="220" />
      <line x1="480" y1="0" x2="480" y2="220" />
      <line x1="520" y1="0" x2="520" y2="220" />
      <line x1="560" y1="0" x2="560" y2="220" />
      <line x1="600" y1="0" x2="600" y2="220" />
      <line x1="640" y1="0" x2="640" y2="220" />
      <line x1="680" y1="0" x2="680" y2="220" />
      <line x1="720" y1="0" x2="720" y2="220" />
      <line x1="760" y1="0" x2="760" y2="220" />
      <!-- Horizontal grid lines -->
      <line x1="0" y1="30" x2="800" y2="30" />
      <line x1="0" y1="60" x2="800" y2="60" />
      <line x1="0" y1="90" x2="800" y2="90" />
      <line x1="0" y1="120" x2="800" y2="120" />
      <line x1="0" y1="150" x2="800" y2="150" />
      <line x1="0" y1="180" x2="800" y2="180" />
    </g>

    <!-- HUD borders -->
    <path d="M 20,40 L 20,20 L 40,20" class="hud-corner" />
    <path d="M 780,40 L 780,20 L 760,20" class="hud-corner" />
    <path d="M 20,180 L 20,200 L 40,200" class="hud-corner" />
    <path d="M 780,180 L 780,200 L 760,200" class="hud-corner" />
    
    <!-- Subtle HUD lines -->
    <line x1="50" y1="20" x2="750" y2="20" class="hud-line" stroke-dasharray="10 15" />
    <line x1="50" y1="200" x2="750" y2="200" class="hud-line" stroke-dasharray="10 15" />

    <!-- Main Content Group -->
    <g transform="translate(0, 5)">
      <!-- Left Skew Bracket -->
      <text x="55" y="110" class="font-space glow-red animate-red" font-weight="900" font-size="64" transform="skewX(-18)">&lt;</text>
      
      <!-- PHOENIX text -->
      <g class="animate-glitch">
        <text x="105" y="110" class="font-space glow-cyan animate-cyan" font-weight="900" font-size="64" letter-spacing="2" transform="skewX(-18)">PHOENIX</text>
      </g>
      
      <!-- Double Slash Separator -->
      <text x="410" y="110" class="font-space glow-red animate-red" font-weight="900" font-size="64" transform="skewX(-18)">//</text>
      
      <!-- SHUBHAM BARIK -->
      <text x="480" y="105" class="font-space text-white" font-weight="900" font-size="40" letter-spacing="1">SHUBHAM</text>
      <text x="480" y="140" class="font-space text-muted" font-weight="400" font-size="28" letter-spacing="3">BARIK</text>

      <!-- Right Skew Bracket -->
      <text x="715" y="110" class="font-space glow-red animate-red" font-weight="900" font-size="64" transform="skewX(-18)">&gt;</text>
      
      <!-- Subtitle -->
      <text x="400" y="182" class="font-mono text-muted" font-weight="700" font-size="12" letter-spacing="4" text-anchor="middle">
        CREATIVE DEVELOPER • FRONTEND ARCHITECT • AI/ML INTEGRATION
      </text>
    </g>
  </svg>
</div>

<br/>

<div align="center">
  <p><strong>Frontend Developer &amp; Designer</strong> focused on crafting immersive, highly interactive web experiences and robust systems. Passionate about bridging creative motion design with clean, high-performance software engineering.</p>
</div>

---

## ⚡ Current Ventures &amp; Highlights

Here are the primary startups I am currently building and engineering. Hover over the interactive brand marks to trigger glows!

<table width="100%" border="0" cellpadding="10" cellspacing="0">
  <tr>
    <td width="50%" align="center" valign="top" style="border: 1px solid rgba(255,255,255,0.05); border-radius: 12px; background: rgba(15,23,42,0.15); padding: 15px;">
      <!-- AlgoClash SVG Wordmark -->
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 570 110" width="100%" style="display: block; margin: auto;">
        <defs>
          <filter id="cyan-glow" x="-20%" y="-20%" width="140%" height="140%">
            <feGaussianBlur stdDeviation="4" result="blur" />
            <feMerge>
              <feMergeNode in="blur" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
          <filter id="red-glow" x="-20%" y="-20%" width="140%" height="140%">
            <feGaussianBlur stdDeviation="4" result="blur" />
            <feMerge>
              <feMergeNode in="blur" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
          <style>
            @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;900&amp;display=swap');
            .font-space {
              font-family: 'Space Grotesk', -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
            }
            .glow-red {
              filter: url(#red-glow);
              fill: #FF3B30;
            }
            .glow-cyan {
              filter: url(#cyan-glow);
              fill: #00F2FE;
            }
            .text-white {
              fill: #FFFFFF;
            }
            .animate-pulse-red {
              animation: pulse-red 3s infinite ease-in-out;
            }
            .animate-pulse-cyan {
              animation: pulse-cyan 4s infinite ease-in-out;
            }
            @keyframes pulse-red {
              0%, 100% { opacity: 0.85; filter: drop-shadow(0 0 5px rgba(255, 59, 48, 0.5)); }
              50% { opacity: 1; filter: drop-shadow(0 0 12px rgba(255, 59, 48, 0.85)); }
            }
            @keyframes pulse-cyan {
              0%, 100% { opacity: 0.85; filter: drop-shadow(0 0 5px rgba(0, 242, 254, 0.5)); }
              50% { opacity: 1; filter: drop-shadow(0 0 12px rgba(0, 242, 254, 0.85)); }
            }
            .algoclash-container:hover .glow-cyan {
              fill: #00F2FE !important;
              filter: drop-shadow(0 0 15px rgba(0, 242, 254, 0.95)) !important;
            }
            .algoclash-container:hover .glow-red {
              fill: #FF3B30 !important;
              filter: drop-shadow(0 0 15px rgba(255, 59, 48, 0.95)) !important;
            }
          </style>
        </defs>
        <rect width="100%" height="100%" rx="12" fill="#030712" />
        <g class="algoclash-container" transform="translate(15, 20)">
          <text x="10" y="55" class="font-space glow-red" font-weight="900" font-size="48" transform="skewX(-18)">&lt;</text>
          <text x="50" y="55" class="font-space text-white" font-weight="400" font-size="48" letter-spacing="1">algo</text>
          <text x="160" y="55" class="font-space glow-red animate-pulse-red" font-weight="900" font-size="48" transform="skewX(-18)">//</text>
          <g transform="translate(225, 20) skewX(-18) scale(0.9)" class="glow-cyan animate-pulse-cyan">
            <path d="M 0 8 L 8 0 L 36 0 L 36 10 L 12 10 L 12 36 L 36 36 L 36 46 L 8 46 L 0 38 Z" />
            <path d="M 46 0 L 58 0 L 58 36 L 82 36 L 82 46 L 46 46 Z" />
            <path d="M 92 46 L 92 8 L 100 0 L 120 0 L 128 8 L 128 46 L 116 46 L 116 30 L 104 30 L 104 46 Z M 104 20 L 116 20 L 116 10 L 104 10 Z" />
            <path d="M 138 8 L 146 0 L 174 0 L 174 10 L 150 10 L 150 18 L 166 18 L 174 26 L 174 38 L 166 46 L 138 46 L 138 36 L 162 36 L 162 28 L 146 28 L 138 20 Z" />
            <path d="M 184 0 L 196 0 L 196 18 L 212 18 L 212 0 L 224 0 L 224 46 L 212 46 L 212 28 L 196 28 L 196 46 L 184 46 Z" />
          </g>
          <text x="495" y="55" class="font-space glow-red" font-weight="900" font-size="48" transform="skewX(-18)">&gt;</text>
          <text x="270" y="82" class="font-space" font-weight="bold" font-size="8" letter-spacing="6" fill="#4b5563" text-anchor="middle">CODE • CLASH • CONQUER</text>
        </g>
      </svg>
    </td>
    <td width="50%" align="center" valign="top" style="border: 1px solid rgba(255,255,255,0.05); border-radius: 12px; background: rgba(15,23,42,0.15); padding: 15px;">
      <!-- Syntrox SVG Wordmark -->
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 110" width="100%" fill="none">
        <defs>
          <filter id="neon-cyan-glow" x="-20%" y="-20%" width="140%" height="140%">
            <feGaussianBlur stdDeviation="3" result="blur" />
            <feMerge>
              <feMergeNode in="blur" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
          <filter id="neon-magenta-glow" x="-20%" y="-20%" width="140%" height="140%">
            <feGaussianBlur stdDeviation="3" result="blur" />
            <feMerge>
              <feMergeNode in="blur" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
          <style>
            @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@600&amp;family=JetBrains+Mono:wght@400;700&amp;display=swap');
            .wordmark-text {
              font-family: 'Space Grotesk', sans-serif;
              font-weight: 600;
              font-size: 54px;
              letter-spacing: -0.025em;
              dominant-baseline: alphabetic;
            }
            .suffix-text {
              font-family: 'JetBrains Mono', monospace;
              font-weight: 400;
              font-size: 30px;
              dominant-baseline: alphabetic;
            }
            .math-text {
              font-family: 'Space Grotesk', sans-serif;
              font-style: italic;
              font-weight: 600;
              font-size: 36px;
              letter-spacing: 0.05em;
              dominant-baseline: alphabetic;
            }
            .fill-text { fill: #ffffff; }
            .fill-dot { fill: #3b82f6; }
            .fill-ai { fill: #64748b; }
            .stroke-hex { stroke: #ffffff; }
            .fill-hex-dot { fill: #ffffff; }
            .fill-math { fill: #ffffff; }
            
            @keyframes reveal-letter {
              0% { opacity: 0; fill: #3b82f6; }
              50% { opacity: 0.4; fill: #3b82f6; }
              100% { opacity: 1; fill: #ffffff; }
            }
            @keyframes reveal-dot {
              0% { opacity: 0; transform: translateX(-6px); }
              100% { opacity: 1; transform: translateX(0); }
            }
            @keyframes reveal-ai {
              0% { opacity: 0; transform: translateX(-4px); }
              100% { opacity: 1; transform: translateX(0); }
            }
            .letter {
              opacity: 0;
              animation: reveal-letter 0.5s cubic-bezier(0.19, 1, 0.22, 1) forwards;
            }
            .l-s { animation-delay: 0.10s; }
            .l-y { animation-delay: 0.18s; }
            .l-n { animation-delay: 0.26s; }
            .l-t { animation-delay: 0.34s; }
            .l-r { animation-delay: 0.42s; }
            .l-x { animation-delay: 0.58s; }
            .l-dot {
              opacity: 0;
              animation: reveal-dot 0.4s cubic-bezier(0.19, 1, 0.22, 1) forwards;
              animation-delay: 0.75s;
            }
            .l-ai {
              opacity: 0;
              animation: reveal-ai 0.4s cubic-bezier(0.19, 1, 0.22, 1) forwards;
              animation-delay: 0.85s;
            }
            @keyframes draw-hex {
              0% { stroke-dashoffset: 300; opacity: 0; }
              100% { stroke-dashoffset: 0; opacity: 1; }
            }
            .hex-outer {
              stroke-dasharray: 300;
              stroke-dashoffset: 300;
              animation: draw-hex 1.2s cubic-bezier(0.19, 1, 0.22, 1) forwards;
              animation-delay: 0.45s;
            }
            .hex-inner {
              opacity: 0;
              animation: fade-in-hex 0.8s cubic-bezier(0.19, 1, 0.22, 1) forwards;
              animation-delay: 0.85s;
            }
            .hex-dot {
              opacity: 0;
              animation: fade-in-hex-dot 0.8s cubic-bezier(0.19, 1, 0.22, 1) forwards;
              animation-delay: 1.05s;
            }
            @keyframes fade-in-hex { to { opacity: 0.3; } }
            @keyframes fade-in-hex-dot { to { opacity: 0.5; } }
            
            .syntrox-container { cursor: pointer; }
            .syntrox-container:hover .letter {
              fill: #22d3ee !important;
              filter: drop-shadow(0 0 5px #22d3ee);
              transition: fill 0.2s, filter 0.2s;
            }
            .syntrox-container:hover .hex-outer {
              stroke: #22d3ee !important;
              filter: drop-shadow(0 0 7px #22d3ee);
              transition: stroke 0.2s, filter 0.2s;
            }
            
            @keyframes master-wordmark-glitch {
              0%, 74%, 77%, 79%, 81%, 85%, 100% { opacity: 1; transform: none; filter: none; }
              75% { opacity: 0.3; transform: skewX(-8deg) scaleY(0.95) translateX(-2px); filter: drop-shadow(2px 0 0 #22d3ee) drop-shadow(-2px 0 0 #f43f5e); }
              76%, 78%, 80% { opacity: 0; transform: translateY(1px); }
              82% { opacity: 0.4; transform: skewX(12deg) scaleX(1.05) translateX(3px); filter: drop-shadow(-3px 0 0 #22d3ee) drop-shadow(3px 0 0 #f43f5e); }
              83% { opacity: 0.1; transform: translateY(-2px); }
              84% { opacity: 0.8; transform: skewX(-5deg); }
            }
            @keyframes master-math-glitch {
              0%, 74%, 77%, 79%, 81%, 85%, 100% { opacity: 0; transform: none; visibility: hidden; }
              75%, 76%, 78%, 80%, 82%, 83%, 84% { opacity: 1; visibility: visible; transform: skewX(-3deg); filter: drop-shadow(3px 0 0 #22d3ee) drop-shadow(-3px 0 0 #f43f5e) drop-shadow(0 0 8px #22d3ee); }
            }
            .wordmark-group { animation: master-wordmark-glitch 12s infinite; }
            .math-group { opacity: 0; visibility: hidden; animation: master-math-glitch 12s infinite; }
            @keyframes hex-pulse {
              0%, 100% { filter: none; }
              50% { filter: drop-shadow(0 0 5px #22d3ee); }
            }
            .hex-o-group { transform-origin: 203px 44px; animation: hex-pulse 4s infinite ease-in-out; animation-delay: 2s; }
          </style>
        </defs>
        <rect width="100%" height="100%" rx="12" fill="#030712" />
        <g class="syntrox-container" transform="translate(20, 0)">
          <g class="wordmark-group">
            <text x="20" y="68" class="wordmark-text fill-text">
              <tspan class="letter l-s">S</tspan>
              <tspan class="letter l-y">Y</tspan>
              <tspan class="letter l-n">N</tspan>
              <tspan class="letter l-t">T</tspan>
              <tspan class="letter l-r">R</tspan>
              <tspan class="letter l-x" dx="38">X</tspan>
            </text>
            <g class="hex-o-group" transform="translate(186, 23) scale(0.42)">
              <polygon class="hex-outer stroke-hex" points="50,5 93,27.5 93,72.5 50,95 7,72.5 7,27.5" stroke-width="7" stroke-linejoin="round" fill="none" />
              <polygon class="hex-inner stroke-hex" points="50,28 69,39 69,61 50,72 31,61 31,39" stroke-width="2.5" stroke-linejoin="round" fill="none" />
              <circle class="hex-dot fill-hex-dot" cx="50" cy="50" r="4" />
            </g>
            <text x="312" y="68" class="suffix-text">
              <tspan class="l-dot fill-dot">.</tspan>
              <tspan class="l-ai fill-ai">ai</tspan>
            </text>
          </g>
          <g class="math-group">
            <text x="20" y="60" class="math-text fill-math">∇²Ψ − (1/c²)∂²Ψ/∂t² = 0</text>
            <line x1="15" y1="46" x2="480" y2="46" stroke="#22d3ee" stroke-width="1" opacity="0.3" stroke-dasharray="5 15" />
          </g>
        </g>
      </svg>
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
