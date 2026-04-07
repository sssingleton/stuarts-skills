# Plugin Reference Database

## Table of Contents
1. [EQ Plugins](#eq-plugins)
2. [Compressors](#compressors)
3. [Reverbs](#reverbs)
4. [Delays](#delays)
5. [Saturation & Harmonics](#saturation--harmonics)
6. [Specialty Processors](#specialty-processors)
7. [Mastering Tools](#mastering-tools)
8. [Budget Tiers](#budget-tiers)

---

## EQ Plugins

### Surgical / Transparent
| Plugin | Strengths | Best For | Price Tier |
|--------|-----------|----------|------------|
| FabFilter Pro-Q 3 | Dynamic EQ mode, spectrum analyzer, mid/side, linear phase option | Everything — the Swiss army knife | $$ |
| Logic Channel EQ | Zero latency, built-in analyzer, free with Logic | Quick surgical cuts during tracking or mixing | Free (with Logic) |
| TDR Nova (GE) | Dynamic EQ, very transparent, free version available | Budget-friendly surgical work | Free / $ |
| Sonnox Oxford EQ | Extremely clean, multiple filter types | Mastering-grade precision | $$$ |

### Tonal / Character
| Plugin | Character | Best For | Price Tier |
|--------|-----------|----------|------------|
| UAD Neve 1073 | Rich harmonic saturation, musical lows and highs | Drums, guitars, vocals needing warmth | $$$ |
| UAD Neve 1084 | Similar to 1073 with more flexible mid control | Detailed tonal shaping with color | $$$ |
| Waves SSL E-Channel | Punchy, forward, the sound of 80s-90s records | Rock drums, aggressive vocals | $ |
| Waves SSL G-Channel | Slightly smoother than E, versatile | Full mix duties, all genres | $ |
| Maag EQ4 | Famous "Air Band" at 40kHz that adds sparkle without harshness | Vocals, acoustic guitars, overheads | $$ |
| Pultec EQP-1A (various) | Broad, musical curves, simultaneous boost/cut trick at same freq | Bass, kick drums, vocal sweetening | $-$$$ |
| Plugin Alliance Brainworx bx_console SSL 4000 E/G | Full console emulation with per-channel variation | Complete mixing workflow | $$ |

### Mid/Side EQ Tips
Mid/side EQ is powerful for mastering and bus work:
- Boost the **side** channel above 8kHz for width and air without making the center brighter
- Cut low frequencies from the **side** channel below 200Hz to tighten the low end in mono
- FabFilter Pro-Q 3 and Brainworx plugins handle mid/side natively

---

## Compressors

### Fast / Aggressive (FET-style — modeled on the 1176)
| Plugin | Character | Best For | Settings to Start |
|--------|-----------|----------|-------------------|
| Waves CLA-76 | Punchy, aggressive, fast | Vocals, snare, room mics, guitars | Ratio 4:1, Attack 3-5, Release 5-7 |
| UAD 1176 Rev A/E | Highest fidelity 1176 emulation | Same as above, premium quality | Same starting points |
| Arturia Comp FET-76 | Good alternative, included in FX Collection | Budget-friendly 1176 work | Same starting points |
| Logic Compressor (Platinum) | Surprisingly good FET-style mode | Quick work when you don't need character | Auto release, ratio 4:1 |

**1176 "All Buttons" trick:** Engaging all ratio buttons simultaneously creates a heavily squashed, distorted compression — legendary on room mics, parallel drum bus, and aggressive vocal effects. In plugin versions, look for the "All" or "British Mode" setting. Use in parallel (blend with dry signal) for controlled aggression.

### Smooth / Musical (Opto-style — modeled on the LA-2A)
| Plugin | Character | Best For | Notes |
|--------|-----------|----------|-------|
| Waves CLA-2A | Warm, program-dependent, smooth | Vocals, bass guitar, acoustic guitar | Peak Reduction to taste, Gain to compensate |
| UAD LA-2A | Most accurate LA-2A model available | Premium vocal chains | Same approach |
| Analog Obsession LALA | Free, surprisingly good opto emulation | Budget vocal compression | Free |
| Logic Compressor (Opto) | Decent opto-style behavior | Quick smoothing duties | Works well for basic needs |

### Glue / Bus (VCA-style — modeled on the SSL G-Bus)
| Plugin | Character | Best For | Settings to Start |
|--------|-----------|----------|-------------------|
| Waves SSL G-Bus Comp | The "glue" sound — holds a bus together | Drum bus, mix bus, group buses | Ratio 2:1, Attack 10-30ms, Release auto, 1-3dB GR |
| UAD SSL G-Bus | More detailed emulation of the hardware | Same duties, premium quality | Same starting points |
| Cytomic The Glue | Very accurate SSL emulation, well-loved | Mix bus, drum bus | Ratio 2, Attack 10, Release A |
| Logic Compressor (VCA) | Clean VCA compression | Utility bus compression | Ratio 2:1, light touch |

### Multiband Compression
| Plugin | Best For | Notes |
|--------|----------|-------|
| FabFilter Pro-MB | Precision multiband with dynamic EQ-like behavior | Transparent, surgical |
| Waves C6 | Six-band multiband/dynamic EQ hybrid | Great for de-essing at bus level too |
| iZotope Ozone Dynamics | Mastering-grade multiband | Part of the Ozone suite |
| Logic Multipressor | Functional multiband compressor | Can be harsh if pushed — use gently |

### Parallel Compression Setup (Logic Pro)
Send the dry channel to a bus, insert an aggressive compressor on that bus (heavy ratio, fast attack, 10-20dB of gain reduction), then blend the compressed bus underneath the dry signal. This preserves transients while adding sustain and weight. Essential technique for drums, vocals, and bass.

---

## Reverbs

### Algorithmic
| Plugin | Character | Best For | Starting Settings |
|--------|-----------|----------|-------------------|
| Valhalla VintageVerb | Lush, characterful, multiple algorithms | Vocals, guitars, synths, creative effects | 1980s or Now mode, 1.5-2.5s decay |
| Valhalla Room | Natural, realistic room simulations | Acoustic instruments, drums, natural vocal space | Large Room, 0.8-1.5s decay |
| FabFilter Pro-R 2 | Precise, modern, excellent for surgical reverb | Pop vocals, R&B, anything needing clarity | Shape the decay curve per frequency band |
| Logic ChromaVerb | Surprisingly excellent, multiple room types | General-purpose, especially Hall and Room | Hall or Room, 1-2s, damping to taste |
| Soundtoys Little Plate | Beautiful, simple plate reverb | Vocals, snare, guitars | Mix low, decay 2-4s, no pre-delay |

### Convolution (Impulse Response)
| Plugin | Best For | Notes |
|--------|----------|-------|
| Logic Space Designer | Real room/hall emulations from IR samples | Great for realistic spaces, included with Logic |
| Waves IR-1 | Large IR library, studio/hall simulations | Classic convolution reverb |
| Altiverb | The gold standard of convolution reverb | Massive IR library from real spaces worldwide |

### Reverb Engineering Tips
- **Pre-delay** (20-80ms): Separates the dry vocal from the reverb tail, maintaining clarity and intelligibility. Longer pre-delay = more upfront vocal with reverb behind it.
- **EQ your reverbs:** High-pass the reverb return at 200-300Hz (keeps it out of the low-end mud) and low-pass at 6-10kHz (removes sibilance and harshness from the reverb tail).
- **Decay time by tempo:** Faster tempo → shorter decay. A 120 BPM pop track might want 1-1.5s decay; a 70 BPM ballad can handle 2.5-3.5s.
- **Plate vs. Hall vs. Room:** Plate reverbs are bright and dense (great for vocals and snare). Halls are expansive and deep (great for creating epic space). Rooms are natural and intimate (great for making things sound like they're in a real space together).

---

## Delays

| Plugin | Character | Best For | Notes |
|--------|-----------|----------|-------|
| Soundtoys EchoBoy | Every delay type you'll ever need in one plugin | Vocal throws, rhythmic delays, slapback, ping-pong | Style presets are incredible starting points |
| Valhalla Delay | Deep, creative, tape/BBD/digital modes | Sound design, ambient, creative production | Diffusion control is unique and powerful |
| Logic Tape Delay | Warm, musical tape simulation | Slapback, subtle thickening, country-style delays | Built-in filtering and modulation |
| Logic Stereo Delay | Clean digital delay with ping-pong | Rhythmic delays, tempo-synced patterns | Free, zero-latency |
| Soundtoys PrimalTap | Lo-fi, characterful, 80s-style | Creative effects, modulated delays, lo-fi vocals | Unique freeze and speed controls |

### Delay Engineering Tips
- **Slapback delay** (60-120ms, no feedback): Adds thickness and width without obvious echo. Essential for rockabilly vocals, country guitars, and pop vocal thickening.
- **Tempo-synced throws:** Set delay to quarter-note or dotted-eighth, automate sends to catch the last word of a phrase. Creates rhythmic movement without cluttering the arrangement.
- **Duck the delay:** Use sidechain compression on the delay return, keyed from the dry vocal. The delay ducks when the vocal is singing and blooms in the gaps. Keeps things clean.

---

## Saturation & Harmonics

| Plugin | Character | Best For | Notes |
|--------|-----------|----------|-------|
| Soundtoys Decapitator | Five analog saturation styles from subtle to destroyed | Drums, bass, vocals, synths | The "Punish" button is parallel saturation |
| Plugin Alliance Black Box HG-2 | Tube harmonics, triode/pentode character | Warming up digital recordings, mix bus | Subtle settings go a long way |
| Slate VTM (Virtual Tape Machines) | Tape saturation, subtle compression, HF rolloff | Mix bus cohesion, warming individual tracks | 15 IPS for subtle, 7.5 IPS for more color |
| Soundtoys Radiator | Vintage tube amp character | Lo-fi vocals, bass guitar character, guitar warmth | Based on Altec tube preamp |
| Logic Overdrive | Simple but effective | Quick grit on drums, bass, synths | Don't overlook stock plugins |
| Kazrog KClip | Clean clipper — adds loudness without pumping | Drum bus, mix bus, parallel clipping | Different from compression — shears peaks |

---

## Specialty Processors

### De-Essers
| Plugin | Approach | Best For |
|--------|----------|----------|
| FabFilter Pro-DS | Transparent, wide/narrow band modes | Precise de-essing without artifacts |
| Waves R-De-Esser | Simple, effective, visual feedback | Quick vocal de-essing |
| Oeksound Soothe2 | Dynamic resonance suppressor (not a traditional de-esser) | Harshness across any source — vocals, guitars, cymbals |

### Transient Shapers
| Plugin | Best For | Notes |
|--------|----------|-------|
| Waves Smack Attack | Adding or reducing transient punch | Drums, percussion, plucked instruments |
| SPL Transient Designer (various) | Classic transient shaping | More attack = more punch; more sustain = more room sound |
| Logic Enveloper | Built-in transient shaper | Simple but effective for basic shaping |

### Stereo Imaging
| Plugin | Best For | Notes |
|--------|----------|-------|
| iZotope Ozone Imager (free) | Checking and adjusting stereo width | Free standalone or part of Ozone suite |
| Waves S1 Stereo Imager | Width control with visual feedback | Classic tool for bus and master work |
| Brainworx bx_stereomaker | Mono to stereo conversion | Making mono sources feel wider |

---

## Mastering Tools

| Plugin | Role | Notes |
|--------|------|-------|
| FabFilter Pro-L 2 | Limiter — best transparent limiter available | Multiple algorithms, true-peak detection |
| Waves L2 Ultramaximizer | Limiter — classic brickwall | Still on thousands of hit records |
| iZotope Ozone 11 | Complete mastering suite | EQ, dynamics, imager, exciter, limiter in one |
| Brainworx bx_masterdesk | Simple one-knob-ish mastering | Good for quick masters, limited control |
| FabFilter Pro-Q 3 (linear phase) | Mastering EQ | Switch to linear phase mode for mastering |
| FabFilter Pro-MB | Mastering multiband | Transparent, musical multiband compression |

---

## Budget Tiers

### Free / Stock (Logic Pro Only)
You can make a professional mix with only Logic's stock plugins. The Channel EQ, Compressor (especially Platinum and VCA modes), ChromaVerb, Space Designer, Tape Delay, and Multipressor are all genuinely capable tools. Don't let anyone tell you otherwise.

### Essential Starter Kit (~$200-400)
- **Valhalla VintageVerb** ($50) — reverb
- **Valhalla Room** ($50) — reverb
- **Soundtoys 5 Bundle** (wait for sales ~$200-300) — delay, saturation, effects
- **FabFilter Pro-Q 3** (~$180) — EQ
- **iZotope Ozone Imager** (free) — stereo imaging

### Professional Toolkit (~$800-1500)
Add to the above:
- **FabFilter Pro-C 2** (~$180) — compression
- **FabFilter Pro-L 2** (~$180) — mastering limiter
- **FabFilter Pro-DS** (~$180) — de-essing
- **Waves CLA-76 + CLA-2A** (wait for sales ~$30 each) — character compression
- **Waves SSL G-Bus** (sale ~$30) — bus glue
- **Oeksound Soothe2** (~$200) — resonance suppression

### No-Compromise Setup (~$3000+)
Add to the above:
- **UAD Neve / SSL / 1176 / LA-2A** — highest fidelity emulations
- **Altiverb** — convolution reverb
- **iZotope Ozone 11 Advanced** — complete mastering suite
- **Plugin Alliance annual subscription** — access to everything
