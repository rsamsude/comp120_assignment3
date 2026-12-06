# comp120_assignment3
COMP120_versioncontrol.
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>OOP Snake Arcade — 4 Pillars Edition</title>
    <!-- Tailwind CSS for clean, modern, responsive UI styling -->
    <script src="https://cdn.tailwindcss.com"></script>
    <!-- Google Fonts: Inter & JetBrains Mono for crisp typography and code inspection -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-deep: #070b14;
            --panel-bg: #0f172a;
            --neon-emerald: #10b981;
            --neon-cyan: #06b6d4;
            --neon-amber: #f59e0b;
            --neon-rose: #f43f5e;
            --neon-violet: #a855f7;
        }

        body {
            font-family: 'Inter', sans-serif;
            background-color: var(--bg-deep);
            color: #f8fafc;
            overflow-x: hidden;
            touch-action: manipulation;
            user-select: none;
        }

        .font-mono-code {
            font-family: 'JetBrains Mono', monospace;
        }

        /* Neon Arcade Button Styling */
        .arcade-btn {
            transition: all 0.16s cubic-bezier(0.4, 0, 0.2, 1);
            box-shadow: 0 4px 14px 0 rgba(0, 0, 0, 0.4);
        }
        .arcade-btn:hover:not(:disabled) {
            transform: translateY(-1px);
            filter: brightness(1.12);
        }
        .arcade-btn:active:not(:disabled) {
            transform: translateY(1px) scale(0.98);
        }

        /* Glowing Canvas Container */
        .canvas-frame {
            box-shadow: 0 0 35px rgba(16, 185, 129, 0.12), inset 0 0 20px rgba(0, 0, 0, 0.6);
            border: 1px solid rgba(51, 65, 85, 0.8);
            background: radial-gradient(circle at center, #0f172a 0%, #060911 100%);
        }

        /* Pillar Highlight Pulse Animation when triggered in real-time */
        @keyframes pillarFlash {
            0% { background-color: rgba(16, 185, 129, 0.28); border-color: rgba(16, 185, 129, 0.9); }
            100% { background-color: rgba(15, 23, 42, 0.75); border-color: rgba(51, 65, 85, 0.6); }
        }
        .pillar-active {
            animation: pillarFlash 0.65s ease-out;
        }

        /* Custom Scrollbar for OOP Inspector */
        ::-webkit-scrollbar {
            width: 6px;
            height: 6px;
        }
        ::-webkit-scrollbar-track {
            background: #090d16;
        }
        ::-webkit-scrollbar-thumb {
            background: #334155;
            border-radius: 9999px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: #475569;
        }
    </style>
</head>
<body class="min-h-screen flex flex-col justify-between">

    <!-- Top Navigation & Game Header -->
    <header class="w-full border-b border-slate-800/80 bg-slate-950/80 backdrop-blur-md sticky top-0 z-30">
        <div class="max-w-7xl mx-auto px-4 py-3 flex flex-wrap items-center justify-between gap-3">
            <!-- Brand Title -->
            <div class="flex items-center gap-3">
                <div class="w-9 h-9 rounded-xl bg-gradient-to-br from-emerald-500 to-cyan-600 flex items-center justify-center shadow-lg shadow-emerald-500/20">
                    <svg class="w-5 h-5 text-slate-950" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" d="M13 10V3L4 14h7v7l9-11h-7z"/>
                    </svg>
                </div>
                <div>
                    <h1 class="text-base sm:text-lg font-extrabold tracking-tight bg-gradient-to-r from-emerald-400 via-cyan-300 to-indigo-400 bg-clip-text text-transparent">
                        OOP SNAKE ARCADE
                    </h1>
                    <p class="text-[11px] text-slate-400 hidden sm:block">Encapsulation &bull; Inheritance &bull; Polymorphism &bull; Abstraction</p>
                </div>
            </div>

            <!-- Live HUD Counters -->
            <div class="flex items-center gap-2 sm:gap-4">
                <div class="bg-slate-900/90 border border-slate-800 rounded-xl px-3 py-1.5 text-center min-w-[74px]">
                    <div class="text-[10px] uppercase tracking-wider text-slate-400 font-semibold">Score</div>
                    <div id="hud-score" class="text-base sm:text-lg font-bold font-mono-code text-emerald-400">0</div>
                </div>
                <div class="bg-slate-900/90 border border-slate-800 rounded-xl px-3 py-1.5 text-center min-w-[74px]">
                    <div class="text-[10px] uppercase tracking-wider text-slate-400 font-semibold">Best</div>
                    <div id="hud-highscore" class="text-base sm:text-lg font-bold font-mono-code text-amber-400">0</div>
                </div>
                <div class="bg-slate-900/90 border border-slate-800 rounded-xl px-3 py-1.5 text-center min-w-[68px]">
                    <div class="text-[10px] uppercase tracking-wider text-slate-400 font-semibold">Level</div>
                    <div id="hud-level" class="text-base sm:text-lg font-bold font-mono-code text-cyan-400">1</div>
                </div>
            </div>

            <!-- Action Controls -->
            <div class="flex items-center gap-2">
                <button id="btn-mute" title="Toggle Web Audio Synthesizer" class="arcade-btn p-2.5 rounded-xl bg-slate-800/90 hover:bg-slate-700 border border-slate-700 text-slate-200">
                    <!-- Sound On Icon -->
                    <svg id="icon-sound-on" class="w-5 h-5 text-emerald-400" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" d="M15.536 8.464a5 5 0 010 7.072m2.828-9.9a9 9 0 010 12.728M5.586 15H4a1 1 0 01-1-1v-4a1 1 0 011-1h1.586l4.707-4.707C10.923 3.663 12 4.109 12 5v14c0 .891-1.077 1.337-1.707.707L5.586 15z"/>
                    </svg>
                    <!-- Sound Off Icon -->
                    <svg id="icon-sound-off" class="w-5 h-5 text-rose-400 hidden" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" d="M5.586 15H4a1 1 0 01-1-1v-4a1 1 0 011-1h1.586l4.707-4.707C10.923 3.663 12 4.109 12 5v14c0 .891-1.077 1.337-1.707.707L5.586 15zM17 14l2-2m0 0l2-2m-2 2l-2-2m2 2l2 2"/>
                    </svg>
                </button>

                <button id="btn-pause" class="arcade-btn px-3 py-2 rounded-xl bg-slate-800/90 hover:bg-slate-700 border border-slate-700 text-xs sm:text-sm font-semibold text-slate-200 flex items-center gap-1.5">
                    <span id="pause-label">Pause</span>
                </button>

                <button id="btn-toggle-inspector" class="arcade-btn px-3 py-2 rounded-xl bg-indigo-600/90 hover:bg-indigo-500 border border-indigo-400/40 text-xs sm:text-sm font-semibold text-white flex items-center gap-1.5 shadow-lg shadow-indigo-600/20">
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" d="M10 20l4-16m4 4l4 4-4 4M6 16l-4-4 4-4"/>
                    </svg>
                    <span class="hidden sm:inline">OOP Inspector</span>
                    <span class="sm:hidden">OOP</span>
                </button>
            </div>
        </div>
    </header>

    <!-- Main Content Workspace: Game Arena + Live OOP Architecture Inspector -->
    <main class="flex-1 max-w-7xl w-full mx-auto px-4 py-4 sm:py-6 flex flex-col lg:flex-row gap-6 items-center lg:items-start justify-center">

        <!-- Left / Center Column: Game Canvas + Food Legend + Touch D-Pad -->
        <div class="flex flex-col items-center w-full max-w-[560px]">
            
            <!-- Polymorphic Consumables Legend Bar -->
            <div class="w-full grid grid-cols-2 sm:grid-cols-4 gap-2 mb-3">
                <div class="bg-slate-900/80 border border-slate-800 rounded-xl px-2.5 py-1.5 flex items-center gap-2">
                    <span class="w-3 h-3 rounded-full bg-rose-500 shadow-[0_0_8px_#f43f5e] shrink-0"></span>
                    <div class="leading-tight">
                        <div class="text-[11px] font-bold text-slate-200">StandardApple</div>
                        <div class="text-[10px] text-slate-400">+10 pts &bull; +1 len</div>
                    </div>
                </div>
                <div class="bg-slate-900/80 border border-slate-800 rounded-xl px-2.5 py-1.5 flex items-center gap-2">
                    <span class="w-3 h-3 rounded-full bg-amber-400 shadow-[0_0_8px_#fbbf24] shrink-0"></span>
                    <div class="leading-tight">
                        <div class="text-[11px] font-bold text-amber-300">GoldenBonus</div>
                        <div class="text-[10px] text-slate-400">+50 pts &bull; +2 len</div>
                    </div>
                </div>
                <div class="bg-slate-900/80 border border-slate-800 rounded-xl px-2.5 py-1.5 flex items-center gap-2">
                    <span class="w-3 h-3 rounded-full bg-cyan-400 shadow-[0_0_8px_#22d3ee] shrink-0"></span>
                    <div class="leading-tight">
                        <div class="text-[11px] font-bold text-cyan-300">SpeedBerry</div>
                        <div class="text-[10px] text-slate-400">+25 pts &bull; Turbo</div>
                    </div>
                </div>
                <div class="bg-slate-900/80 border border-slate-800 rounded-xl px-2.5 py-1.5 flex items-center gap-2">
                    <span class="w-3 h-3 rounded-full bg-purple-400 shadow-[0_0_8px_#c084fc] shrink-0"></span>
                    <div class="leading-tight">
                        <div class="text-[11px] font-bold text-purple-300">ShrinkPotion</div>
                        <div class="text-[10px] text-slate-400">+15 pts &bull; -2 len</div>
                    </div>
                </div>
            </div>

            <!-- Responsive Square Canvas Wrapper -->
            <div id="canvas-wrapper" class="relative w-full aspect-square rounded-2xl canvas-frame overflow-hidden">
                <canvas id="game-canvas" class="w-full h-full block"></canvas>

                <!-- Start / Pause / Game Over Overlay -->
                <div id="game-overlay" class="absolute inset-0 bg-slate-950/80 backdrop-blur-sm flex flex-col items-center justify-center p-6 text-center z-20 transition-opacity duration-200">
                    <div id="overlay-badge" class="px-3 py-1 rounded-full text-xs font-mono-code font-semibold bg-emerald-500/15 text-emerald-400 border border-emerald-500/30 mb-3">
                        READY TO INITIALIZE
                    </div>
                    <h2 id="overlay-title" class="text-2xl sm:text-4xl font-extrabold tracking-tight text-white mb-2">
                        OOP Neon Snake
                    </h2>
                    <p id="overlay-subtitle" class="text-xs sm:text-sm text-slate-300 max-w-sm mb-6 leading-relaxed">
                        Use <span class="font-mono-code text-emerald-400">Arrow Keys</span>, <span class="font-mono-code text-emerald-400">WASD</span>, or swipe to steer. Consume polymorphic entities to grow and boost score!
                    </p>

                    <div id="overlay-stats" class="hidden grid grid-cols-2 gap-3 w-full max-w-xs mb-6">
                        <div class="bg-slate-900/90 border border-slate-800 rounded-xl p-3">
                            <div class="text-[11px] text-slate-400 uppercase">Final Score</div>
                            <div id="final-score" class="text-xl font-bold font-mono-code text-emerald-400">0</div>
                        </div>
                        <div class="bg-slate-900/90 border border-slate-800 rounded-xl p-3">
                            <div class="text-[11px] text-slate-400 uppercase">Snake Length</div>
                            <div id="final-length" class="text-xl font-bold font-mono-code text-cyan-400">3</div>
                        </div>
                    </div>

                    <button id="btn-start-game" class="arcade-btn px-7 py-3.5 rounded-xl bg-gradient-to-r from-emerald-500 to-teal-500 hover:from-emerald-400 hover:to-teal-400 text-slate-950 font-extrabold text-sm sm:text-base tracking-wide shadow-lg shadow-emerald-500/25">
                        START GAME
                    </button>
                </div>
            </div>

            <!-- Mobile / Touch On-Screen D-Pad Controls -->
            <div class="mt-4 grid grid-cols-3 gap-2 w-48 sm:w-52 lg:hidden select-none">
                <div></div>
                <button data-dir="UP" class="dpad-btn arcade-btn h-14 rounded-2xl bg-slate-800/90 active:bg-emerald-600 border border-slate-700 flex items-center justify-center text-slate-200" aria-label="Up">
                    <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M5 15l7-7 7 7"/></svg>
                </button>
                <div></div>
                <button data-dir="LEFT" class="dpad-btn arcade-btn h-14 rounded-2xl bg-slate-800/90 active:bg-emerald-600 border border-slate-700 flex items-center justify-center text-slate-200" aria-label="Left">
                    <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15 19l-7-7 7-7"/></svg>
                </button>
                <button data-dir="DOWN" class="dpad-btn arcade-btn h-14 rounded-2xl bg-slate-800/90 active:bg-emerald-600 border border-slate-700 flex items-center justify-center text-slate-200" aria-label="Down">
                    <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M19 9l-7 7-7-7"/></svg>
                </button>
                <button data-dir="RIGHT" class="dpad-btn arcade-btn h-14 rounded-2xl bg-slate-800/90 active:bg-emerald-600 border border-slate-700 flex items-center justify-center text-slate-200" aria-label="Right">
                    <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M9 5l7 7-7 7"/></svg>
                </button>
            </div>
        </div>

        <!-- Right Column: Live OOP Architecture Inspector Panel -->
        <aside id="oop-inspector-panel" class="w-full lg:w-[460px] bg-slate-900/90 border border-slate-800 rounded-2xl p-4 sm:p-5 shadow-2xl flex flex-col gap-4">
            <div class="flex items-center justify-between border-b border-slate-800 pb-3">
                <div>
                    <h3 class="text-sm sm:text-base font-bold text-white flex items-center gap-2">
                        <span class="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-pulse"></span>
                        Live OOP Architecture Inspector
                    </h3>
                    <p class="text-xs text-slate-400">Real-time telemetry of the 4 OOP pillars in action</p>
                </div>
                <span class="text-[11px] font-mono-code px-2 py-0.5 rounded-md bg-slate-800 text-indigo-300 border border-slate-700">ES2022+</span>
            </div>

            <!-- 1. Inheritance Class Hierarchy Tree -->
            <div class="bg-slate-950/80 border border-slate-800/90 rounded-xl p-3">
                <div class="flex items-center justify-between mb-2">
                    <span class="text-xs font-bold uppercase tracking-wider text-indigo-400">1. Inheritance Hierarchy</span>
                    <span class="text-[10px] font-mono-code text-slate-400">extends &amp; super()</span>
                </div>
                <pre class="text-[11px] sm:text-xs font-mono-code text-slate-300 leading-relaxed overflow-x-auto">
<span class="text-rose-400">GameEntity</span> <span class="text-slate-500">(Abstract Base Class)</span>
 ├── <span class="text-emerald-400 font-semibold">Snake</span> <span class="text-slate-500">(Encapsulates #segments)</span>
 ├── <span class="text-purple-400 font-semibold">ParticleBurst</span> <span class="text-slate-500">(Visual FX Entity)</span>
 └── <span class="text-amber-400">Consumable</span> <span class="text-slate-500">(Abstract Subclass)</span>
      ├── <span class="text-rose-400">StandardApple</span>
      ├── <span class="text-amber-300">GoldenBonusFood</span>
      ├── <span class="text-cyan-300">SpeedBoostBerry</span>
      └── <span class="text-purple-300">ShrinkPotion</span></pre>
            </div>

            <!-- 2. Encapsulation Live Private State Monitor -->
            <div id="card-encapsulation" class="bg-slate-950/80 border border-slate-800/90 rounded-xl p-3 transition-colors">
                <div class="flex items-center justify-between mb-2">
                    <span class="text-xs font-bold uppercase tracking-wider text-emerald-400">2. Encapsulation (#Private Fields)</span>
                    <span class="text-[10px] font-mono-code text-slate-400">Read via Getters</span>
                </div>
                <div class="grid grid-cols-2 gap-2 text-xs font-mono-code">
                    <div class="bg-slate-900/90 p-2 rounded-lg border border-slate-800">
                        <span class="text-slate-400 block text-[10px]">snake.head (getter)</span>
                        <span id="insp-head" class="text-emerald-300 font-semibold">{ x: 10, y: 10 }</span>
                    </div>
                    <div class="bg-slate-900/90 p-2 rounded-lg border border-slate-800">
                        <span class="text-slate-400 block text-[10px]">snake.length (getter)</span>
                        <span id="insp-length" class="text-cyan-300 font-semibold">3 segments</span>
                    </div>
                    <div class="bg-slate-900/90 p-2 rounded-lg border border-slate-800">
                        <span class="text-slate-400 block text-[10px]">#direction (validated)</span>
                        <span id="insp-dir" class="text-amber-300 font-semibold">RIGHT (1, 0)</span>
                    </div>
                    <div class="bg-slate-900/90 p-2 rounded-lg border border-slate-800">
                        <span class="text-slate-400 block text-[10px]">game.#tickInterval</span>
                        <span id="insp-speed" class="text-purple-300 font-semibold">130 ms</span>
                    </div>
                </div>
            </div>

            <!-- 3. Polymorphism Execution Stream -->
            <div id="card-polymorphism" class="bg-slate-950/80 border border-slate-800/90 rounded-xl p-3 transition-colors">
                <div class="flex items-center justify-between mb-1.5">
                    <span class="text-xs font-bold uppercase tracking-wider text-amber-400">3. Polymorphism Dispatch</span>
                    <span class="text-[10px] font-mono-code text-slate-400">entity.applyEffect()</span>
                </div>
                <p class="text-[11px] text-slate-400 mb-2">
                    Zero <code class="text-slate-200">if/switch</code> type checks in engine. Calling <code class="text-amber-300">food.applyEffect(game, snake)</code> dispatches dynamically:
                </p>
                <div id="insp-poly-log" class="bg-slate-900/95 border border-slate-800 rounded-lg p-2.5 font-mono-code text-[11px] text-emerald-300 min-h-[58px] max-h-[84px] overflow-y-auto space-y-1">
                    <div class="text-slate-500">// Eat any food item to observe polymorphic dispatch...</div>
                </div>
            </div>

            <!-- 4. Abstraction Contract Enforcement -->
            <div id="card-abstraction" class="bg-slate-950/80 border border-slate-800/90 rounded-xl p-3">
                <div class="flex items-center justify-between mb-1.5">
                    <span class="text-xs font-bold uppercase tracking-wider text-cyan-400">4. Abstraction Contracts</span>
                    <span class="text-[10px] font-mono-code text-slate-400">new.target guard</span>
                </div>
                <p class="text-[11px] text-slate-300 mb-2">
                    <code class="text-rose-400">GameEntity</code> &amp; <code class="text-amber-400">Consumable</code> enforce abstract contracts (<code class="text-cyan-300">update()</code>, <code class="text-cyan-300">render()</code>, <code class="text-cyan-300">applyEffect()</code>) and block direct instantiation.
                </p>
                <button id="btn-test-abstraction" class="arcade-btn w-full py-2 px-3 rounded-lg bg-slate-800 hover:bg-slate-700 border border-cyan-500/30 text-xs font-mono-code text-cyan-300 flex items-center justify-center gap-2">
                    <span>Test: new GameEntity()</span>
                </button>
                <div id="abstraction-result" class="hidden mt-2 p-2 rounded-lg bg-rose-950/60 border border-rose-500/40 font-mono-code text-[11px] text-rose-300"></div>
            </div>
        </aside>
    </main>

    <!-- =====================================================================
         JAVASCRIPT: COMPLETE OOP ENGINE & WEB AUDIO SYNTHESIZER
         ===================================================================== -->
    <script>
        /**
         * SoundSynthesizer
         * Pure Web Audio API procedural sound generator (zero external audio files).
         */
        class SoundSynthesizer {
            #ctx = null;
            #muted = false;

            constructor() {
                // Lazy initialization on first user interaction
            }

            #ensureContext() {
                if (!this.#ctx) {
                    const AudioCtx = window.AudioContext || window.webkitAudioContext;
                    if (AudioCtx) {
                        this.#ctx = new AudioCtx();
                    }
                }
                if (this.#ctx && this.#ctx.state === 'suspended') {
                    this.#ctx.resume();
                }
            }

            get isMuted() {
                return this.#muted;
            }

            toggleMute() {
                this.#muted = !this.#muted;
                return this.#muted;
            }

            playTone(freq, type = 'sine', duration = 0.12, volume = 0.15, slideFreq = null) {
                if (this.#muted) return;
                try {
                    this.#ensureContext();
                    if (!this.#ctx) return;

                    const osc = this.#ctx.createOscillator();
                    const gain = this.#ctx.createGain();

                    osc.type = type;
                    osc.frequency.setValueAtTime(freq, this.#ctx.currentTime);
                    if (slideFreq) {
                        osc.frequency.exponentialRampToValueAtTime(slideFreq, this.#ctx.currentTime + duration);
                    }

                    gain.gain.setValueAtTime(volume, this.#ctx.currentTime);
                    gain.gain.exponentialRampToValueAtTime(0.001, this.#ctx.currentTime + duration);

                    osc.connect(gain);
                    gain.connect(this.#ctx.destination);

                    osc.start();
                    osc.stop(this.#ctx.currentTime + duration);
                } catch (err) {
                    // Gracefully ignore audio restrictions if blocked
                }
            }

            playEatStandard() {
                this.playTone(520, 'triangle', 0.11, 0.16, 780);
            }

            playEatGolden() {
                this.playTone(587.33, 'sine', 0.09, 0.18);
                setTimeout(() => this.playTone(880, 'triangle', 0.18, 0.2, 1174.66), 75);
            }

            playEatSpeed() {
                this.playTone(360, 'sawtooth', 0.2, 0.12, 960);
            }

            playEatShrink() {
                this.playTone(640, 'sine', 0.18, 0.16, 260);
            }

            playGameOver() {
                this.playTone(300, 'sawtooth', 0.18, 0.18, 220);
                setTimeout(() => this.playTone(210, 'sawtooth', 0.28, 0.18, 110), 150);
            }
        }

        // =========================================================================
        // PILLAR 1: ABSTRACTION
        // Base abstract class enforcing a uniform contract across all game objects.
        // =========================================================================
        class GameEntity {
            #id;
            #createdAt;

            constructor() {
                // Prevent direct instantiation of abstract base class
                if (new.target === GameEntity) {
                    throw new TypeError("Abstraction Error: Cannot instantiate abstract class 'GameEntity' directly.");
                }
                this.#id = crypto.randomUUID ? crypto.randomUUID().slice(0, 8) : Math.random().toString(36).slice(2, 10);
                this.#createdAt = performance.now();
            }

            get id() {
                return this.#id;
            }

            get age() {
                return (performance.now() - this.#createdAt) / 1000;
            }

            /**
             * Abstract method: must be overridden by concrete subclasses.
             * @param {number} deltaTime
             */
            update(deltaTime) {
                throw new Error(`Abstraction Error: Method 'update(deltaTime)' must be implemented by ${this.constructor.name}.`);
            }

            /**
             * Abstract method: must be overridden by concrete subclasses.
             * @param {CanvasRenderingContext2D} ctx
             * @param {number} cellSize
             */
            render(ctx, cellSize) {
                throw new Error(`Abstraction Error: Method 'render(ctx, cellSize)' must be implemented by ${this.constructor.name}.`);
            }
        }

        // =========================================================================
        // PILLAR 2: ENCAPSULATION & PILLAR 3: INHERITANCE
        // Snake inherits from GameEntity and encapsulates its internal state via #fields.
        // =========================================================================
        class Snake extends GameEntity {
            #segments = [];
            #direction = { x: 1, y: 0, label: 'RIGHT' };
            #nextDirection = { x: 1, y: 0, label: 'RIGHT' };
            #pendingGrowth = 0;
            #gridCount;
            #speedBoostTimer = 0;

            constructor(gridCount = 20) {
                super();
                this.#gridCount = gridCount;
                this.reset();
            }

            reset() {
                const mid = Math.floor(this.#gridCount / 2);
                this.#segments = [
                    { x: mid, y: mid },
                    { x: mid - 1, y: mid },
                    { x: mid - 2, y: mid }
                ];
                this.#direction = { x: 1, y: 0, label: 'RIGHT' };
                this.#nextDirection = { x: 1, y: 0, label: 'RIGHT' };
                this.#pendingGrowth = 0;
                this.#speedBoostTimer = 0;
            }

            // Controlled Public Getters (Read-only defensive copies)
            get head() {
                return { ...this.#segments[0] };
            }

            get body() {
                return this.#segments.map(seg => ({ ...seg }));
            }

            get length() {
                return this.#segments.length;
            }

            get directionLabel() {
                return `${this.#direction.label} (${this.#direction.x}, ${this.#direction.y})`;
            }

            get isTurboActive() {
                return this.#speedBoostTimer > 0;
            }

            /**
             * Encapsulated state mutator with validation:
             * Prevents 180-degree self-reversal within the same movement tick.
             */
            setDirection(dx, dy, label) {
                const isOpposite = (dx === -this.#direction.x && dy === -this.#direction.y);
                if (!isOpposite) {
                    this.#nextDirection = { x: dx, y: dy, label };
                }
            }

            grow(amount = 1) {
                this.#pendingGrowth += Math.max(0, amount);
            }

            shrink(amount = 2) {
                // Always preserve a minimum length of 3 segments
                const removable = Math.min(amount, Math.max(0, this.#segments.length - 3));
                for (let i = 0; i < removable; i++) {
                    this.#segments.pop();
                }
            }

            activateTurbo(seconds = 4.5) {
                this.#speedBoostTimer = seconds;
            }

            /**
             * Advances snake grid coordinates by one step.
             */
            step() {
                this.#direction = { ...this.#nextDirection };
                const newHead = {
                    x: this.#segments[0].x + this.#direction.x,
                    y: this.#segments[0].y + this.#direction.y
                };

                this.#segments.unshift(newHead);

                if (this.#pendingGrowth > 0) {
                    this.#pendingGrowth--;
                } else {
                    this.#segments.pop();
                }
            }

            hasWallCollision() {
                const h = this.head;
                return h.x < 0 || h.x >= this.#gridCount || h.y < 0 || h.y >= this.#gridCount;
            }

            hasSelfCollision() {
                const h = this.head;
                for (let i = 1; i < this.#segments.length; i++) {
                    if (this.#segments[i].x === h.x && this.#segments[i].y === h.y) {
                        return true;
                    }
                }
                return false;
            }

            occupies(x, y) {
                return this.#segments.some(seg => seg.x === x && seg.y === y);
            }

            // Polymorphic update implementation
            update(deltaTime) {
                if (this.#speedBoostTimer > 0) {
                    this.#speedBoostTimer = Math.max(0, this.#speedBoostTimer - deltaTime);
                }
            }

            // Polymorphic render implementation
            render(ctx, cellSize) {
                const total = this.#segments.length;

                this.#segments.forEach((seg, index) => {
                    const isHead = index === 0;
                    const ratio = 1 - (index / (total + 2));
                    const padding = isHead ? 1.5 : 2.5;
                    const x = seg.x * cellSize + padding;
                    const y = seg.y * cellSize + padding;
                    const size = cellSize - padding * 2;
                    const radius = isHead ? cellSize * 0.34 : cellSize * 0.26;

                    ctx.save();
                    if (isHead) {
                        ctx.shadowBlur = 14;
                        ctx.shadowColor = this.isTurboActive ? '#22d3ee' : '#10b981';
                        ctx.fillStyle = this.isTurboActive ? '#38bdf8' : '#34d399';
                    } else {
                        ctx.fillStyle = this.isTurboActive
                            ? `rgba(14, 165, 233, ${Math.max(0.35, ratio)})`
                            : `rgba(16, 185, 129, ${Math.max(0.32, ratio)})`;
                    }

                    // Rounded segment rectangle
                    ctx.beginPath();
                    ctx.roundRect(x, y, size, size, radius);
                    ctx.fill();

                    // Draw expressive eyes on the head
                    if (isHead) {
                        ctx.shadowBlur = 0;
                        ctx.fillStyle = '#061018';
                        const eyeOffset = cellSize * 0.22;
                        const eyeRadius = Math.max(2, cellSize * 0.085);
                        const cx = seg.x * cellSize + cellSize / 2;
                        const cy = seg.y * cellSize + cellSize / 2;

                        let e1 = { x: cx, y: cy };
                        let e2 = { x: cx, y: cy };

                        if (this.#direction.x === 1) {
                            e1 = { x: cx + eyeOffset, y: cy - eyeOffset };
                            e2 = { x: cx + eyeOffset, y: cy + eyeOffset };
                        } else if (this.#direction.x === -1) {
                            e1 = { x: cx - eyeOffset, y: cy - eyeOffset };
                            e2 = { x: cx - eyeOffset, y: cy + eyeOffset };
                        } else if (this.#direction.y === -1) {
                            e1 = { x: cx - eyeOffset, y: cy - eyeOffset };
                            e2 = { x: cx + eyeOffset, y: cy - eyeOffset };
                        } else {
                            e1 = { x: cx - eyeOffset, y: cy + eyeOffset };
                            e2 = { x: cx + eyeOffset, y: cy + eyeOffset };
                        }

                        ctx.beginPath();
                        ctx.arc(e1.x, e1.y, eyeRadius, 0, Math.PI * 2);
                        ctx.arc(e2.x, e2.y, eyeRadius, 0, Math.PI * 2);
                        ctx.fill();
                    }
                    ctx.restore();
                });
            }
        }

        // =========================================================================
        // ABSTRACT SUBCLASS: Consumable (Extends GameEntity)
        // Demonstrates multi-level inheritance & polymorphic effect contracts.
        // =========================================================================
        class Consumable extends GameEntity {
            #position;
            #points;
            #primaryColor;
            #glowColor;

            constructor(x, y, points, primaryColor, glowColor) {
                super();
                if (new.target === Consumable) {
                    throw new TypeError("Abstraction Error: Cannot instantiate abstract class 'Consumable' directly.");
                }
                this.#position = { x, y };
                this.#points = points;
                this.#primaryColor = primaryColor;
                this.#glowColor = glowColor;
            }

            get position() {
                return { ...this.#position };
            }

            get points() {
                return this.#points;
            }

            get primaryColor() {
                return this.#primaryColor;
            }

            get glowColor() {
                return this.#glowColor;
            }

            /**
             * Abstract Polymorphic Method:
             * Every food subclass defines its own unique gameplay impact.
             */
            applyEffect(game, snake) {
                throw new Error(`Polymorphism Error: 'applyEffect(game, snake)' must be overridden in ${this.constructor.name}.`);
            }

            update(deltaTime) {
                // Base consumables animate smoothly via this.age inside render()
            }

            render(ctx, cellSize) {
                const { x, y } = this.#position;
                const pulse = 1 + Math.sin(this.age * 6) * 0.1;
                const cx = x * cellSize + cellSize / 2;
                const cy = y * cellSize + cellSize / 2;
                const radius = (cellSize * 0.34) * pulse;

                ctx.save();
                ctx.shadowBlur = 16;
                ctx.shadowColor = this.#glowColor;
                ctx.fillStyle = this.#primaryColor;

                ctx.beginPath();
                ctx.arc(cx, cy, radius, 0, Math.PI * 2);
                ctx.fill();

                // Specular highlight
                ctx.shadowBlur = 0;
                ctx.fillStyle = 'rgba(255, 255, 255, 0.55)';
                ctx.beginPath();
                ctx.arc(cx - radius * 0.3, cy - radius * 0.3, radius * 0.25, 0, Math.PI * 2);
                ctx.fill();
                ctx.restore();
            }
        }

        // =========================================================================
        // CONCRETE POLYMORPHIC CONSUMABLES (4 Distinct Subclasses)
        // =========================================================================

        class StandardApple extends Consumable {
            constructor(x, y) {
                super(x, y, 10, '#f43f5e', '#fb7185');
            }

            applyEffect(game, snake) {
                game.addScore(this.points);
                snake.grow(1);
                game.sound.playEatStandard();
                return `+${this.points} pts, snake.grow(1)`;
            }
        }

        class GoldenBonusFood extends Consumable {
            constructor(x, y) {
                super(x, y, 50, '#fbbf24', '#f59e0b');
            }

            applyEffect(game, snake) {
                game.addScore(this.points);
                snake.grow(2);
                game.sound.playEatGolden();
                return `+${this.points} BONUS pts, snake.grow(2)`;
            }

            // Override render() with a rotating diamond/star aura
            render(ctx, cellSize) {
                const { x, y } = this.position;
                const cx = x * cellSize + cellSize / 2;
                const cy = y * cellSize + cellSize / 2;
                const r = cellSize * 0.38 * (1 + Math.sin(this.age * 8) * 0.12);

                ctx.save();
                ctx.translate(cx, cy);
                ctx.rotate(this.age * 2.2);
                ctx.shadowBlur = 20;
                ctx.shadowColor = this.glowColor;
                ctx.fillStyle = this.primaryColor;

                ctx.beginPath();
                for (let i = 0; i < 4; i++) {
                    const angle = (i * Math.PI) / 2;
                    ctx.lineTo(Math.cos(angle) * r, Math.sin(angle) * r);
                    const innerAngle = angle + Math.PI / 4;
                    ctx.lineTo(Math.cos(innerAngle) * (r * 0.48), Math.sin(innerAngle) * (r * 0.48));
                }
                ctx.closePath();
                ctx.fill();
                ctx.restore();
            }
        }

        class SpeedBoostBerry extends Consumable {
            constructor(x, y) {
                super(x, y, 25, '#22d3ee', '#06b6d4');
            }

            applyEffect(game, snake) {
                game.addScore(this.points);
                snake.grow(1);
                snake.activateTurbo(4.5);
                game.sound.playEatSpeed();
                return `+${this.points} pts, snake.activateTurbo(4.5s)`;
            }

            // Override render() with dual concentric energy rings
            render(ctx, cellSize) {
                super.render(ctx, cellSize);
                const { x, y } = this.position;
                const cx = x * cellSize + cellSize / 2;
                const cy = y * cellSize + cellSize / 2;
                const ringRadius = cellSize * (0.36 + ((this.age * 1.4) % 0.22));

                ctx.save();
                ctx.strokeStyle = 'rgba(34, 211, 238, 0.65)';
                ctx.lineWidth = 1.75;
                ctx.beginPath();
                ctx.arc(cx, cy, ringRadius, 0, Math.PI * 2);
                ctx.stroke();
                ctx.restore();
            }
        }

        class ShrinkPotion extends Consumable {
            constructor(x, y) {
                super(x, y, 15, '#c084fc', '#a855f7');
            }

            applyEffect(game, snake) {
                game.addScore(this.points);
                snake.shrink(2);
                game.sound.playEatShrink();
                return `+${this.points} pts, snake.shrink(2) [Tactical Trim]`;
            }
        }

        // =========================================================================
        // ParticleBurst (Inherits from GameEntity for unified polymorphic loop)
        // =========================================================================
        class ParticleBurst extends GameEntity {
            #particles = [];
            #duration = 0.55;

            constructor(gridX, gridY, color) {
                super();
                for (let i = 0; i < 14; i++) {
                    const angle = (Math.PI * 2 * i) / 14 + (Math.random() - 0.5) * 0.4;
                    const speed = 1.8 + Math.random() * 3.5;
                    this.#particles.push({
                        x: gridX + 0.5,
                        y: gridY + 0.5,
                        vx: Math.cos(angle) * speed,
                        vy: Math.sin(angle) * speed,
                        size: 2.2 + Math.random() * 2.5,
                        color
                    });
                }
            }

            get isFinished() {
                return this.age >= this.#duration;
            }

            update(deltaTime) {
                for (const p of this.#particles) {
                    p.x += p.vx * deltaTime;
                    p.y += p.vy * deltaTime;
                    p.vx *= 0.94;
                    p.vy *= 0.94;
                }
            }

            render(ctx, cellSize) {
                const alpha = Math.max(0, 1 - this.age / this.#duration);
                ctx.save();
                ctx.globalAlpha = alpha;
                for (const p of this.#particles) {
                    ctx.fillStyle = p.color;
                    ctx.shadowBlur = 8;
                    ctx.shadowColor = p.color;
                    ctx.beginPath();
                    ctx.arc(p.x * cellSize, p.y * cellSize, p.size, 0, Math.PI * 2);
                    ctx.fill();
                }
                ctx.restore();
            }
        }

        // =========================================================================
        // SnakeGameEngine: Orchestrates game loop, state, & polymorphic entities
        // =========================================================================
        class SnakeGameEngine {
            #canvas;
            #ctx;
            #gridCount = 20;
            #cellSize = 25;

            #snake;
            #entities = []; // Unified polymorphic entity list
            #score = 0;
            #highScore = 0;
            #level = 1;
            #baseTickMs = 135;
            #stepAccumulator = 0;
            #lastFrameTime = 0;

            #state = 'IDLE'; // IDLE | PLAYING | PAUSED | GAMEOVER
            #sound = new SoundSynthesizer();
            #onInspectorUpdate;

            constructor(canvas, onInspectorUpdate) {
                this.#canvas = canvas;
                this.#ctx = canvas.getContext('2d');
                this.#onInspectorUpdate = onInspectorUpdate;

                this.#highScore = parseInt(localStorage.getItem('oop_snake_highscore') || '0', 10);
                this.#snake = new Snake(this.#gridCount);
                this.#entities = [this.#snake];

                this.resizeCanvas();
                window.addEventListener('resize', () => this.resizeCanvas());
            }

            get sound() {
                return this.#sound;
            }

            get state() {
                return this.#state;
            }

            get score() {
                return this.#score;
            }

            get highScore() {
                return this.#highScore;
            }

            get level() {
                return this.#level;
            }

            get currentTickMs() {
                const levelSpeedup = (this.#level - 1) * 7;
                const raw = Math.max(58, this.#baseTickMs - levelSpeedup);
                return this.#snake.isTurboActive ? Math.max(45, Math.round(raw * 0.68)) : raw;
            }

            resizeCanvas() {
                const wrapper = this.#canvas.parentElement;
                if (!wrapper) return;
                const size = Math.floor(wrapper.clientWidth);
                const dpr = window.devicePixelRatio || 1;
                this.#canvas.width = size * dpr;
                this.#canvas.height = size * dpr;
                this.#ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
                this.#cellSize = size / this.#gridCount;
                this.render();
            }

            startNewGame() {
                this.#score = 0;
                this.#level = 1;
                this.#stepAccumulator = 0;
                this.#snake.reset();
                this.#entities = [this.#snake];

                // Spawn initial primary food + 1 bonus/special item
                this.#spawnConsumable(true);
                this.#spawnConsumable(false);

                this.#state = 'PLAYING';
                this.#updateHUD();
                this.#syncInspector();
            }

            togglePause() {
                if (this.#state === 'PLAYING') {
                    this.#state = 'PAUSED';
                } else if (this.#state === 'PAUSED') {
                    this.#state = 'PLAYING';
                    this.#lastFrameTime = performance.now();
                }
                return this.#state;
            }

            handleDirectionInput(dx, dy, label) {
                if (this.#state !== 'PLAYING') return;
                this.#snake.setDirection(dx, dy, label);
                this.#syncInspector(true);
            }

            addScore(points) {
                this.#score += points;
                this.#level = Math.floor(this.#score / 80) + 1;
                if (this.#score > this.#highScore) {
                    this.#highScore = this.#score;
                    localStorage.setItem('oop_snake_highscore', String(this.#highScore));
                }
                this.#updateHUD();
            }

            /**
             * Factory helper instantiating concrete Consumable subclasses at free cells.
             */
            #spawnConsumable(forceStandard = false) {
                const freeCells = [];
                for (let x = 0; x < this.#gridCount; x++) {
                    for (let y = 0; y < this.#gridCount; y++) {
                        const occupiedByEntity = this.#entities.some(ent => {
                            if (ent instanceof Snake) return ent.occupies(x, y);
                            if (ent instanceof Consumable) return ent.position.x === x && ent.position.y === y;
                            return false;
                        });
                        if (!occupiedByEntity) {
                            freeCells.push({ x, y });
                        }
                    }
                }

                if (freeCells.length === 0) return;
                const spot = freeCells[Math.floor(Math.random() * freeCells.length)];

                let item;
                if (forceStandard) {
                    item = new StandardApple(spot.x, spot.y);
                } else {
                    const roll = Math.random();
                    if (roll < 0.45) {
                        item = new StandardApple(spot.x, spot.y);
                    } else if (roll < 0.70) {
                        item = new GoldenBonusFood(spot.x, spot.y);
                    } else if (roll < 0.88) {
                        item = new SpeedBoostBerry(spot.x, spot.y);
                    } else {
                        item = new ShrinkPotion(spot.x, spot.y);
                    }
                }

                this.#entities.push(item);
            }

            #updateHUD() {
                document.getElementById('hud-score').textContent = this.#score;
                document.getElementById('hud-highscore').textContent = this.#highScore;
                document.getElementById('hud-level').textContent = this.#level;
            }

            #syncInspector(flashEncapsulation = false) {
                if (this.#onInspectorUpdate) {
                    this.#onInspectorUpdate({
                        head: this.#snake.head,
                        length: this.#snake.length,
                        direction: this.#snake.directionLabel,
                        tickMs: this.currentTickMs,
                        flashEncapsulation
                    });
                }
            }

            #triggerGameOver() {
                this.#state = 'GAMEOVER';
                this.#sound.playGameOver();

                const overlay = document.getElementById('game-overlay');
                document.getElementById('overlay-badge').textContent = 'COLLISION DETECTED';
                document.getElementById('overlay-badge').className = 'px-3 py-1 rounded-full text-xs font-mono-code font-semibold bg-rose-500/20 text-rose-400 border border-rose-500/40 mb-3';
                document.getElementById('overlay-title').textContent = 'Game Over';
                document.getElementById('overlay-subtitle').textContent = 'The snake collided with a boundary or its own encapsulated #segments.';
                document.getElementById('final-score').textContent = this.#score;
                document.getElementById('final-length').textContent = this.#snake.length;
                document.getElementById('overlay-stats').classList.remove('hidden');
                document.getElementById('btn-start-game').textContent = 'PLAY AGAIN';
                overlay.classList.remove('hidden');
            }

            /**
             * Main 60fps requestAnimationFrame loop.
             */
            startLoop() {
                this.#lastFrameTime = performance.now();
                const loop = (now) => {
                    const deltaTime = Math.min(0.1, (now - this.#lastFrameTime) / 1000);
                    this.#lastFrameTime = now;

                    this.update(deltaTime);
                    this.render();

                    requestAnimationFrame(loop);
                };
                requestAnimationFrame(loop);
            }

            update(deltaTime) {
                if (this.#state !== 'PLAYING') return;

                // 1. Polymorphically update all entities in the scene
                for (const entity of this.#entities) {
                    entity.update(deltaTime);
                }

                // Clean up expired particle bursts
                this.#entities = this.#entities.filter(ent => !(ent instanceof ParticleBurst && ent.isFinished));

                // 2. Grid-stepped movement accumulator
                this.#stepAccumulator += deltaTime * 1000;
                const tickMs = this.currentTickMs;

                if (this.#stepAccumulator >= tickMs) {
                    this.#stepAccumulator -= tickMs;
                    this.#snake.step();

                    // Check wall or self collisions
                    if (this.#snake.hasWallCollision() || this.#snake.hasSelfCollision()) {
                        this.#triggerGameOver();
                        return;
                    }

                    // Check consumption of any Consumable subclass
                    const head = this.#snake.head;
                    const eatenIndex = this.#entities.findIndex(
                        ent => ent instanceof Consumable && ent.position.x === head.x && ent.position.y === head.y
                    );

                    if (eatenIndex !== -1) {
                        const food = this.#entities[eatenIndex];
                        this.#entities.splice(eatenIndex, 1);

                        // POLYMORPHIC DISPATCH: Zero switch/if-else on food type!
                        const summary = food.applyEffect(this, this.#snake);

                        // Spawn visual particle burst
                        this.#entities.push(new ParticleBurst(head.x, head.y, food.primaryColor));

                        // Log polymorphic execution in the live OOP Inspector
                        if (window.logPolymorphicEvent) {
                            window.logPolymorphicEvent(food.constructor.name, summary);
                        }

                        // Maintain at least 2 consumables on the board
                        const activeFoods = this.#entities.filter(e => e instanceof Consumable);
                        if (activeFoods.length < 2) {
                            this.#spawnConsumable(activeFoods.length === 0);
                        }
                    }

                    this.#syncInspector(false);
                }
            }

            render() {
                const size = this.#cellSize * this.#gridCount;
                const ctx = this.#ctx;

                // Clear background
                ctx.clearRect(0, 0, size, size);

                // Draw subtle neon arena grid
                ctx.strokeStyle = 'rgba(30, 41, 59, 0.55)';
                ctx.lineWidth = 1;
                for (let i = 1; i < this.#gridCount; i++) {
                    const pos = i * this.#cellSize;
                    ctx.beginPath();
                    ctx.moveTo(pos, 0);
                    ctx.lineTo(pos, size);
                    ctx.stroke();

                    ctx.beginPath();
                    ctx.moveTo(0, pos);
                    ctx.lineTo(size, pos);
                    ctx.stroke();
                }

                // POLYMORPHIC RENDERING: Every entity draws itself via entity.render(ctx, cellSize)
                for (const entity of this.#entities) {
                    entity.render(ctx, this.#cellSize);
                }
            }
        }

        // =========================================================================
        // UI WIRING, INPUT LISTENERS & LIVE OOP INSPECTOR TELEMETRY
        // =========================================================================
        window.onload = function () {
            const canvas = document.getElementById('game-canvas');
            const overlay = document.getElementById('game-overlay');
            const btnStart = document.getElementById('btn-start-game');
            const btnPause = document.getElementById('btn-pause');
            const pauseLabel = document.getElementById('pause-label');
            const btnMute = document.getElementById('btn-mute');
            const btnToggleInspector = document.getElementById('btn-toggle-inspector');
            const inspectorPanel = document.getElementById('oop-inspector-panel');

            // Live Inspector Telemetry Updater
            const updateInspectorUI = ({ head, length, direction, tickMs, flashEncapsulation }) => {
                document.getElementById('insp-head').textContent = `{ x: ${head.x}, y: ${head.y} }`;
                document.getElementById('insp-length').textContent = `${length} segments`;
                document.getElementById('insp-dir').textContent = direction;
                document.getElementById('insp-speed').textContent = `${tickMs} ms`;

                if (flashEncapsulation) {
                    const card = document.getElementById('card-encapsulation');
                    card.classList.remove('pillar-active');
                    void card.offsetWidth; // trigger reflow
                    card.classList.add('pillar-active');
                }
            };

            // Global logger for Polymorphic dispatch card
            window.logPolymorphicEvent = (className, effectSummary) => {
                const logBox = document.getElementById('insp-poly-log');
                const card = document.getElementById('card-polymorphism');

                if (logBox.firstElementChild && logBox.firstElementChild.classList.contains('text-slate-500')) {
                    logBox.innerHTML = '';
                }

                const entry = document.createElement('div');
                entry.innerHTML = `<span class="text-amber-300 font-semibold">${className}</span>.applyEffect() &rarr; <span class="text-slate-200">${effectSummary}</span>`;
                logBox.prepend(entry);

                while (logBox.children.length > 5) {
                    logBox.removeChild(logBox.lastChild);
                }

                card.classList.remove('pillar-active');
                void card.offsetWidth;
                card.classList.add('pillar-active');
            };

            const game = new SnakeGameEngine(canvas, updateInspectorUI);
            game.startLoop();

            // Start / Restart Button
            btnStart.addEventListener('click', () => {
                overlay.classList.add('hidden');
                document.getElementById('overlay-stats').classList.add('hidden');
                pauseLabel.textContent = 'Pause';
                game.startNewGame();
            });

            // Pause / Resume Button
            const handlePauseToggle = () => {
                const newState = game.togglePause();
                if (newState === 'PAUSED') {
                    pauseLabel.textContent = 'Resume';
                    document.getElementById('overlay-badge').textContent = 'SIMULATION PAUSED';
                    document.getElementById('overlay-badge').className = 'px-3 py-1 rounded-full text-xs font-mono-code font-semibold bg-amber-500/20 text-amber-300 border border-amber-500/40 mb-3';
                    document.getElementById('overlay-title').textContent = 'Paused';
                    document.getElementById('overlay-subtitle').textContent = 'Press Space, P, or click Resume to continue playing.';
                    document.getElementById('overlay-stats').classList.add('hidden');
                    document.getElementById('btn-start-game').textContent = 'RESTART GAME';
                    overlay.classList.remove('hidden');
                } else if (newState === 'PLAYING') {
                    pauseLabel.textContent = 'Pause';
                    overlay.classList.add('hidden');
                }
            };
            btnPause.addEventListener('click', handlePauseToggle);

            // Mute Toggle
            btnMute.addEventListener('click', () => {
                const muted = game.sound.toggleMute();
                document.getElementById('icon-sound-on').classList.toggle('hidden', muted);
                document.getElementById('icon-sound-off').classList.toggle('hidden', !muted);
            });

            // Toggle OOP Architecture Inspector Drawer
            btnToggleInspector.addEventListener('click', () => {
                inspectorPanel.classList.toggle('hidden');
                setTimeout(() => game.resizeCanvas(), 50);
            });

            // Abstraction Contract Demonstration Button
            document.getElementById('btn-test-abstraction').addEventListener('click', () => {
                const resultBox = document.getElementById('abstraction-result');
                try {
                    new GameEntity();
                } catch (err) {
                    resultBox.textContent = `Caught ${err.name}: ${err.message}`;
                    resultBox.classList.remove('hidden');
                }
            });

            // Keyboard Controls (Arrows, WASD, Space/P for Pause)
            window.addEventListener('keydown', (e) => {
                const key = e.key.toLowerCase();
                if (['arrowup', 'arrowdown', 'arrowleft', 'arrowright', ' '].includes(key)) {
                    e.preventDefault();
                }

                if (key === 'arrowup' || key === 'w') game.handleDirectionInput(0, -1, 'UP');
                else if (key === 'arrowdown' || key === 's') game.handleDirectionInput(0, 1, 'DOWN');
                else if (key === 'arrowleft' || key === 'a') game.handleDirectionInput(-1, 0, 'LEFT');
                else if (key === 'arrowright' || key === 'd') game.handleDirectionInput(1, 0, 'RIGHT');
                else if (key === 'p' || key === ' ') {
                    if (game.state === 'PLAYING' || game.state === 'PAUSED') {
                        handlePauseToggle();
                    }
                }
            });

            // On-Screen Mobile D-Pad Buttons
            document.querySelectorAll('.dpad-btn').forEach(btn => {
                btn.addEventListener('click', () => {
                    const dir = btn.dataset.dir;
                    if (dir === 'UP') game.handleDirectionInput(0, -1, 'UP');
                    if (dir === 'DOWN') game.handleDirectionInput(0, 1, 'DOWN');
                    if (dir === 'LEFT') game.handleDirectionInput(-1, 0, 'LEFT');
                    if (dir === 'RIGHT') game.handleDirectionInput(1, 0, 'RIGHT');
                });
            });

            // Touch Swipe Gestures on Canvas
            let touchStartX = 0;
            let touchStartY = 0;
            canvas.addEventListener('touchstart', (e) => {
                if (e.touches.length > 0) {
                    touchStartX = e.touches[0].clientX;
                    touchStartY = e.touches[0].clientY;
                }
            }, { passive: true });

            canvas.addEventListener('touchend', (e) => {
                if (e.changedTouches.length === 0) return;
                const dx = e.changedTouches[0].clientX - touchStartX;
                const dy = e.changedTouches[0].clientY - touchStartY;
                if (Math.abs(dx) < 20 && Math.abs(dy) < 20) return;

                if (Math.abs(dx) > Math.abs(dy)) {
                    if (dx > 0) game.handleDirectionInput(1, 0, 'RIGHT');
                    else game.handleDirectionInput(-1, 0, 'LEFT');
                } else {
                    if (dy > 0) game.handleDirectionInput(0, 1, 'DOWN');
                    else game.handleDirectionInput(0, -1, 'UP');
                }
            }, { passive: true });
        };
    </script>
</body>
</html>
