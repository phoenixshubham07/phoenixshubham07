import React from 'react';

/**
 * AlgoClash Revamped Wordmark Component
 * 
 * A self-contained, high-performance React component representing the official,
 * revamped AlgoClash wordmark. 
 * 
 * Features:
 * - Upright 'algo' in clean geometric sans-serif (Space Grotesk style).
 * - 18-degree skewed crimson double slash '//' and cyan stenciled 'CLASH'.
 * - Custom neon glow filters and shadow effects.
 * - Zero external dependencies (uses CSS keyframes for premium animations if enabled).
 */
export const LogoWordmark = ({ 
  fontSize = '28px', 
  animated = true,
  primaryColor = '#FFFFFF',
  accentCrimson = '#FF3B30',
  accentCyan = '#00F2FE',
  bracketColor = '#FF3B30',
  bracketGlow = 'rgba(255, 59, 48, 0.65)',
  style = {},
  ...props 
}) => {
  // Glow inline styles
  const cyanGlowFilter = 'drop-shadow(0 0 10px rgba(0, 242, 254, 0.6))';
  const redGlowFilter = 'drop-shadow(0 0 10px rgba(255, 59, 48, 0.6))';

  return (
    <div 
      style={{
        display: 'inline-flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        fontSize: fontSize,
        fontWeight: 900,
        textTransform: 'uppercase',
        color: primaryColor,
        userSelect: 'none',
        lineHeight: 1,
        fontFamily: "'Space Grotesk', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif",
        backgroundColor: 'transparent',
        padding: '10px',
        ...style
      }}
      {...props}
    >
      {/* CSS Keyframes for neon pulses and slide-in animations */}
      {animated && (
        <style>{`
          @keyframes glitch-slide-left {
            0% { transform: translateX(30px); opacity: 0; }
            100% { transform: translateX(0); opacity: 1; }
          }
          @keyframes glitch-slide-right {
            0% { transform: translateX(-30px); opacity: 0; }
            100% { transform: translateX(0); opacity: 1; }
          }
          @keyframes fade-in-scale {
            0% { transform: scale(0.8); opacity: 0; }
            100% { transform: scale(1); opacity: 1; }
          }
          @keyframes glow-pulse {
            0%, 100% { filter: drop-shadow(0 0 8px rgba(255, 59, 48, 0.5)); }
            50% { filter: drop-shadow(0 0 15px rgba(255, 59, 48, 0.8)); }
          }
          @keyframes cyan-glow-pulse {
            0%, 100% { filter: drop-shadow(0 0 8px rgba(0, 242, 254, 0.5)); }
            50% { filter: drop-shadow(0 0 15px rgba(0, 242, 254, 0.8)); }
          }
          .animate-left-bracket {
            animation: glitch-slide-left 0.6s cubic-bezier(0.16, 1, 0.3, 1) forwards;
          }
          .animate-right-bracket {
            animation: glitch-slide-right 0.6s cubic-bezier(0.16, 1, 0.3, 1) forwards;
          }
          .animate-separator {
            animation: fade-in-scale 0.5s cubic-bezier(0.16, 1, 0.3, 1) forwards, glow-pulse 3s infinite ease-in-out;
          }
          .animate-clash {
            animation: fade-in-scale 0.7s cubic-bezier(0.16, 1, 0.3, 1) forwards, cyan-glow-pulse 4s infinite ease-in-out;
          }
          .letter-fade {
            opacity: 0;
            animation: fade-in-scale 0.4s cubic-bezier(0.16, 1, 0.3, 1) forwards;
          }
        `}</style>
      )}

      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        {/* Left Bracket */}
        <span 
          className={animated ? 'animate-left-bracket' : ''}
          style={{ 
            display: 'inline-block', 
            color: bracketColor, 
            marginRight: '0.16em', 
            transform: 'skewX(-18deg)',
            filter: redGlowFilter,
            transition: 'all 0.3s ease'
          }}
        >
          &lt;
        </span>

        {/* 'algo' text segment */}
        <span style={{ 
          display: 'flex', 
          color: primaryColor, 
          letterSpacing: '0.04em', 
          fontWeight: 400, 
          fontStyle: 'normal', 
          textTransform: 'none' 
        }}>
          {'algo'.split('').map((char, idx) => (
            <span 
              key={`algo-${idx}`}
              className={animated ? 'letter-fade' : ''}
              style={{ 
                display: 'inline-block',
                animationDelay: animated ? `${0.1 + idx * 0.05}s` : '0s',
                animationFillMode: 'forwards'
              }}
            >
              {char}
            </span>
          ))}
        </span>

        {/* Asymmetrical Double Slash separator */}
        <span 
          className={animated ? 'animate-separator' : ''}
          style={{ 
            display: 'inline-block', 
            marginLeft: '0.08em', 
            marginRight: '0.22em', 
            letterSpacing: '-0.20em',
            color: accentCrimson, 
            transform: 'skewX(-18deg)',
            filter: redGlowFilter,
            fontWeight: 900
          }}
        >
          //
        </span>

        {/* 'CLASH' stenciled segment */}
        <span 
          className={animated ? 'animate-clash' : ''}
          style={{ 
            display: 'inline-flex', 
            alignItems: 'center',
            color: accentCyan,
            filter: cyanGlowFilter,
            marginLeft: '0.04em',
            transform: 'skewX(-18deg)'
          }}
        >
          <svg 
            style={{ height: '0.72em', width: 'auto', display: 'block' }} 
            viewBox="0 0 224 46" 
            fill="none" 
            xmlns="http://www.w3.org/2000/svg"
          >
            {/* C */}
            <path d="M 0 8 L 8 0 L 36 0 L 36 10 L 12 10 L 12 36 L 36 36 L 36 46 L 8 46 L 0 38 Z" fill="currentColor" />
            {/* L */}
            <path d="M 46 0 L 58 0 L 58 36 L 82 36 L 82 46 L 46 46 Z" fill="currentColor" />
            {/* A */}
            <path d="M 92 46 L 92 8 L 100 0 L 120 0 L 128 8 L 128 46 L 116 46 L 116 30 L 104 30 L 104 46 Z M 104 20 L 116 20 L 116 10 L 104 10 Z" fill="currentColor" />
            {/* S */}
            <path d="M 138 8 L 146 0 L 174 0 L 174 10 L 150 10 L 150 18 L 166 18 L 174 26 L 174 38 L 166 46 L 138 46 L 138 36 L 162 36 L 162 28 L 146 28 L 138 20 Z" fill="currentColor" />
            {/* H */}
            <path d="M 184 0 L 196 0 L 196 18 L 212 18 L 212 0 L 224 0 L 224 46 L 212 46 L 212 28 L 196 28 L 196 46 L 184 46 Z" fill="currentColor" />
          </svg>
        </span>

        {/* Right Bracket */}
        <span 
          className={animated ? 'animate-right-bracket' : ''}
          style={{ 
            display: 'inline-block', 
            color: bracketColor, 
            marginLeft: '0.16em', 
            transform: 'skewX(-18deg)',
            filter: redGlowFilter,
            transition: 'all 0.3s ease'
          }}
        >
          &gt;
        </span>
      </div>
    </div>
  );
};
