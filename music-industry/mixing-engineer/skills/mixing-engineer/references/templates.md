# Mix Templates by Genre

## Table of Contents
1. [Universal Session Setup (Logic Pro)](#universal-session-setup-logic-pro)
2. [Rock / Alternative / Indie](#rock--alternative--indie)
3. [Pop / Singer-Songwriter](#pop--singer-songwriter)
4. [Hip-Hop / R&B / Trap](#hip-hop--rb--trap)
5. [Country](#country)
6. [Bus Processing Chains](#bus-processing-chains)

---

## Universal Session Setup (Logic Pro)

### Track Organization & Color Coding
Organize tracks into groups by instrument type. Color coding makes navigation instant:
- **Red/Orange**: Drums & Percussion
- **Yellow**: Bass
- **Green**: Guitars
- **Blue**: Keys / Synths / Pads
- **Purple**: Vocals (lead, doubles, harmonies, ad-libs)
- **Pink**: Effects returns (reverbs, delays)
- **Gray**: Reference tracks, stems, notes

### Bus Routing Architecture
Create these buses before you start mixing:

| Bus | Purpose | Typical Processing |
|-----|---------|-------------------|
| Drum Bus | Sum all drum/perc tracks | Glue compression (SSL-type), EQ, parallel compression send |
| Bass Bus | Sum bass elements | Light compression, low-end shaping |
| Music Bus | Sum guitars, keys, synths | Broad tonal EQ, light compression for cohesion |
| Vocal Bus | Sum all vocals | De-essing at bus level, compression, EQ |
| FX Bus | Sum all reverb/delay returns | Master control of all effects, EQ to shape |
| Mix Bus | Everything feeds here | Final glue compression, tonal EQ, saturation |

### VCA Groups (Logic Pro Tip)
Use VCA faders for volume control without altering the signal going to your buses. This preserves send levels and bus processing behavior while giving you a single fader to ride overall levels. In Logic, create Track Stack → Folder Stack for this behavior.

### Monitor Path
- Import 2-3 reference tracks onto a dedicated track routed directly to Stereo Out (bypassing Mix Bus)
- Use a gain plugin to level-match references to your mix level
- A/B constantly throughout the mix process

---

## Rock / Alternative / Indie

### The Sound
Punchy drums, driving guitars with midrange presence, bass that you feel in your chest, and vocals that cut through the wall of sound without being clinical. The mix should have energy, edge, and dynamic range — sections should breathe.

### Drum Processing

**Kick:**
- Gate or strip silence to remove bleed (Logic's built-in Noise Gate works well)
- HPF at 30-40Hz (sub-rumble cleanup)
- Subtractive EQ: cut boxiness at 300-400Hz (-3 to -5dB, narrow Q)
- Additive EQ: boost beater attack at 3-5kHz (+2-4dB), sub weight at 50-60Hz (+2-3dB)
- Compression: 1176-style, ratio 4:1, medium attack (let the transient through), fast release. 3-6dB of gain reduction.
- Optional: parallel distortion for extra weight (Decapitator or Soundtoys Devil-Loc)

**Snare:**
- Gate to control bleed (especially hi-hat bleed)
- HPF at 80-100Hz
- Cut ring/boxiness at 400-600Hz if needed
- Boost crack at 2-5kHz, body at 150-200Hz
- Compression: 1176-style, medium attack, medium release. 4-8dB of gain reduction for aggressive snare.
- Parallel compression on the snare bus for extra sustain and weight

**Overheads / Room Mics:**
- HPF at 200-300Hz (let the close mics handle the low end)
- These are your "picture" of the kit — the close mics are the details
- Room mics: crush with heavy compression (1176 all-buttons or similar) and blend underneath for size. This is the "big rock drums" trick.
- Transient shaper on room mics: reduce attack, increase sustain for a more ambient, washy room sound. Or increase attack for a more defined room.

**Drum Bus:**
- SSL G-Bus Compressor: ratio 2:1, attack 10ms, release auto, 2-4dB gain reduction. This is the "glue."
- Optional: gentle EQ to lift the snap (8-10kHz shelf, +1-2dB) and tighten low end (HPF at 30Hz, boost at 60Hz)
- Parallel compression bus: heavy 1176 or Distressor-style compression blended underneath at -10 to -15dB

### Guitar Processing

**Electric Guitars:**
- HPF at 80-120Hz (guitars don't need that low-end rumble)
- The midrange (800Hz-3kHz) is where guitars live — don't scoop it out or you'll lose presence and the guitars will fight for space with the bass
- For heavy/distorted guitars: cut some 200-400Hz boxiness, boost presence at 2-4kHz, add air at 10kHz+
- Compression is often light — distortion is already compression. Use it mainly for clean sections.
- Pan rhythm guitars hard left and right (L100/R100) for width. Let the center be for lead guitar, vocals, kick, snare, and bass.

**Acoustic Guitars:**
- HPF at 80-150Hz (depending on role — higher if it's a rhythmic strummer, lower if it's carrying the bottom)
- Cut low-mid mud at 200-300Hz
- Presence boost at 3-5kHz, air at 10-12kHz
- Light compression (LA-2A style) to smooth dynamics, especially for fingerpicking

### Bass Processing

**Bass Guitar (Rock):**
- Often a blend of DI and amp mic tracks. The DI gives you clean low end, the amp gives you midrange grit and character.
- HPF at 30-40Hz (subsonic cleanup)
- EQ: cut muddy frequencies at 200-300Hz if needed, boost midrange growl at 700Hz-1kHz for it to cut through on small speakers
- Compression: LA-2A style for smooth sustain, or 1176 for more punch
- Sidechain from kick drum: subtle, just enough to create space for the kick's initial transient (1-3dB of gain reduction, fast release)

### Vocal Approach (Rock)
Vocals in rock need to cut through a dense arrangement without sounding thin or processed. More aggressive compression than pop (don't be afraid of 8-12dB of gain reduction on an 1176), less reverb (the band provides the "room"), and more midrange presence. A short plate reverb (1-1.5s) and a slap delay (80-100ms) often give enough dimension without washing things out.

### Reference Tracks
- Foo Fighters — *The Colour and the Shape* (punchy, aggressive, clear)
- Radiohead — *OK Computer* (atmospheric, dynamic, creative)
- The Killers — *Hot Fuss* (bright, driving, big room)
- Arctic Monkeys — *AM* (tight, modern, dark)

---

## Pop / Singer-Songwriter

### The Sound
Pristine, polished, wide, and vocal-forward. The vocal is everything — it should feel like the singer is standing right in front of you, intimate and clear, with the music creating a supportive bed. Modern pop has big low end, tight rhythmic elements, and lots of stereo width.

### Drum/Beat Processing

**Programmed Drums (Pop):**
- Often sample-replaced or layered — the "drums" might be a blend of acoustic samples and electronic hits
- Compression: lighter than rock, preserve the punch and clarity
- EQ: scoop low-mids (200-400Hz) for that clean pop sound, boost top end (8-12kHz) for sparkle
- Sidechain pumping: subtle sidechain on pads/synths from the kick for that rhythmic breathing effect

**Acoustic Drums (Singer-Songwriter):**
- More natural, less processed than rock or pop
- Room mics are important for the sense of space
- Lighter compression overall — let the dynamics breathe
- Overhead-forward mix (overheads carry the kit picture, close mics add detail)

### Vocal Processing (Pop)

This is where pop mixing lives or dies. The vocal chain is everything:

1. **Clip gain ride** — Tedious but essential. Get the vocal within 3dB of dynamic range before plugins. This means every phrase, every word if necessary.
2. **Tuning** — Logic Flex Pitch or Melodyne for transparent pitch correction. How heavy depends on style — modern pop is often very tight, singer-songwriter can be looser.
3. **HPF at 80-100Hz**
4. **De-ess early** (before compression) if sibilance is extreme; otherwise after compression
5. **Compression stage 1:** Fast compressor (1176-style, 4:1, ~4-8dB GR) for peak control
6. **Compression stage 2:** Slow compressor (LA-2A style, 2-4dB GR) for smooth envelope
7. **EQ:** Cut 200-400Hz mud, presence boost at 3-5kHz (where intelligibility lives), air shelf at 10-12kHz with a smooth analog-modeled EQ (Maag Air Band or Pultec-style)
8. **Soothe2 or dynamic EQ** at 2-5kHz to tame harshness that only appears on loud phrases
9. **Stereo doubles:** Pan hard left/right, compress heavily, tuck under the lead vocal at -6 to -10dB. They add width without being consciously heard.
10. **Reverb:** Short plate (1-1.5s) for intimacy + longer hall (2-3s, very low in the mix) for depth. Pre-delay of 40-60ms on both to keep the vocal upfront.
11. **Delay:** Dotted-eighth note for rhythmic movement, tempo-synced, duck behind the vocal

### Keys / Synths / Pads

- HPF aggressively — if it's a pad, it probably doesn't need anything below 200Hz
- Stereo width: synth pads can be very wide. Use stereo imaging to push them to the edges of the stereo field.
- Sidechain to vocal: subtle sidechain compression or volume ducking on pads/keys whenever the vocal is singing. This automatically makes space for the vocal.
- Saturation: light tube saturation can make digital synths feel warmer and more organic

### Reference Tracks
- Billie Eilish — *When We All Fall Asleep* (intimate, sub-heavy, production-forward)
- Taylor Swift — *1989* / *Midnights* (polished pop, vocal-forward, wide)
- Olivia Rodrigo — *SOUR* (bridges pop and rock, raw emotion with polish)
- Phoebe Bridgers — *Punisher* (singer-songwriter with production depth)

---

## Hip-Hop / R&B / Trap

### The Sound
Vocals are intimate and upfront — like the singer/rapper is in your head, not in a room. The low end is massive and precise. 808s should shake the chest while remaining clean and defined. The top end is crispy and detailed without harshness. Snares and hi-hats are bright and punchy, cutting through the bass. Minimal reverb on lead vocals; space comes from delay and width processing.

### 808 / Sub Bass Processing

The 808 IS the bass in hip-hop/trap. It demands special treatment:

- **Tuning matters:** Make sure the 808 is in key with the song. An out-of-tune 808 will ruin the entire low end.
- **HPF at 25-30Hz** (protect against sub-subsonic content that eats headroom)
- **Distortion/saturation** for audibility on small speakers: the fundamental of an 808 might be 30-50Hz, which laptop speakers can't reproduce. Light saturation (Decapitator on low, or Soundtoys Radiator) adds harmonics at 60Hz, 90Hz, 120Hz that small speakers CAN reproduce, making the 808 "heard" everywhere.
- **Compression:** Very gentle if any — you want the sustain and tail to remain smooth. If the 808 is inconsistent, a slow opto compressor (LA-2A) evens it out without killing the envelope.
- **Sidechain from kick:** The kick and 808 cannot occupy the same space at the same time. Use sidechain compression with a fast attack and fast release — just enough to duck the 808 for 20-50ms when the kick hits. This makes both punch hard.
- **Mono below 100Hz:** Use a stereo imaging plugin to collapse everything below 100Hz to mono. This tightens the low end and ensures translation to all playback systems.

### Kick Processing (Hip-Hop)
- Often a short, punchy sample that clicks at 2-5kHz and thumps at 60-80Hz
- The kick is the transient; the 808 is the sustain. They work as a team.
- Minimal processing — maybe a transient shaper to increase attack, and a gentle EQ to scoop 200-400Hz

### Snare / Clap Processing
- Bright, cracking, present at 2-5kHz with a body at 150-250Hz
- Compression: fast attack, fast release, 4:1 — shape the transient
- Layering is common: clap + snare sample + white noise transient, combined and processed together
- Reverb: very short gated reverb or none at all — keep it dry and upfront

### Hi-Hat Processing
- The rhythm of the track — hats carry the groove in trap and modern R&B
- HPF at 300-500Hz, LPF at 12-15kHz (control brightness)
- Panning: straight hats centered, rolls can pan left/right for movement
- Light compression to even out velocity, or leave dynamic for groove

### Vocal Processing (Hip-Hop / R&B)

**Rap vocals:**
1. Clip gain for consistency
2. HPF at 80-100Hz
3. Aggressive compression: 1176 at 8:1 or higher, fast attack, fast release, heavy gain reduction (8-15dB). Rap vocals need to be consistently loud over the beat.
4. EQ: presence boost at 4-6kHz for clarity and diction, possible low-mid cut at 300Hz
5. De-esser: aggressive — sibilance is amplified by heavy compression
6. Parallel saturation: duplicate the vocal, saturate it heavily, tuck it underneath for texture and grit
7. Delay: subtle stereo delay (20-40ms, one side slightly longer) for width, or a tempo-synced delay for effect
8. Reverb: minimal to none on lead. Maybe a very short room (0.3-0.5s) at very low level just to take the edge off. Wet reverb on rap vocals sounds amateur.

**R&B vocals:**
- Similar chain but smoother compression (LA-2A as the primary, 1176 just for peak catching)
- More reverb acceptable — a short plate or room to create intimacy
- Harmonic warmth: tube saturation (Soundtoys Radiator or UAD Neve preamp)
- Autotune/pitch correction: can be an intentional effect (visible tuning artifacts for modern R&B sound) or transparent (Melodyne for natural correction)

### Reference Tracks
- Drake — *Take Care* / *Nothing Was The Same* (Noah "40" Shebib's signature: atmospheric, dark, sub-heavy)
- Kendrick Lamar — *DAMN.* (punchy, vocal-forward, dynamic)
- SZA — *SOS* (R&B production depth, vocal intimacy)
- Travis Scott — *ASTROWORLD* (creative production, heavy 808s, spatial effects)
- Metro Boomin — any production (definitive modern trap sound, 808 management)

---

## Country

### The Sound
Natural, warm, honest, and present. Country mixes should feel like real musicians in a room together. The vocal is clear and conversational — not hyped or heavily processed. Acoustic instruments (guitar, fiddle, pedal steel, mandolin) should sound like themselves, not like they've been through a processor factory. Modern country has more production and low-end weight, but the core is still organic.

### Drum Processing (Country)

**Kick:**
- Warm, felt-beater thump rather than clicky attack
- EQ: body at 60-100Hz, gentle attack at 2-3kHz (not as aggressive as rock)
- Compression: moderate, ratio 3:1-4:1, medium attack/release
- Country kick is supportive, not dominating

**Snare:**
- Natural crack and ring — don't over-process or gate too aggressively
- The snare ring is part of the country sound
- EQ: body at 200Hz, crack at 3-5kHz, less hi-fi top-end than pop
- Compression: moderate, let the dynamics breathe

**Room Sound:**
- Very important in country — the room mics create the sense of musicians playing together
- Less compression on room mics than rock — keep it natural
- The overhead/room balance is often more prominent in country than other genres

### Guitar Processing (Country)

**Acoustic Guitar (primary instrument in many country songs):**
- Often the foundation of the arrangement — needs to be clear and present
- HPF at 80-100Hz
- Scoop low-mid mud at 200-300Hz
- Presence at 3-5kHz, string detail at 8-12kHz
- Light compression (LA-2A style) for fingerpicking, almost none for strumming
- Stereo acoustic: if tracked with two mics or a stereo pair, pan to taste (50L/50R to 80L/80R)

**Electric Guitar (country tones):**
- Cleaner tones than rock — think Telecaster and Fender amps
- Less gain means the dynamics and pick attack are more important
- EQ: presence at 2-4kHz, some top-end sparkle at 8kHz+
- Compression: light, preserve the pick dynamics
- Slapback delay (80-120ms, one repeat, no feedback) — the defining country guitar effect

**Pedal Steel / Dobro:**
- Very dynamic instruments — gentle compression to even them out
- Midrange presence without harshness — careful EQ around 2-4kHz
- Reverb: a warm plate or room, medium decay (1.5-2s)
- Panning: often slightly off-center to create space for the vocal

### Bass (Country)
- Often clean bass guitar or upright/standup bass
- Warm, round, supportive — not aggressive
- EQ: fundamental at 60-100Hz, upper harmonics at 700-1kHz for definition
- Compression: LA-2A style for smooth, even bass that supports without calling attention
- Sidechain from kick: very subtle in country — just enough to prevent masking

### Vocal Processing (Country)

Country vocals need to sound natural, present, and emotionally connected. Over-processing is the enemy.

1. Clip gain for consistency
2. HPF at 80-100Hz
3. Light compression: LA-2A style primarily, 3-5dB of gain reduction. The vocals should still breathe and have dynamic range.
4. EQ: presence at 3-5kHz for intelligibility, warmth at 200-250Hz (don't cut it all — country vocals benefit from body), air at 10kHz
5. De-esser: light touch — just tame the worst offenders
6. Reverb: room or hall reverb (1.5-2.5s decay), more than hip-hop but less than ballad pop. Pre-delay of 30-50ms. Country reverb should sound like a real space, not an effect.
7. Delay: slapback delay is traditional (80-120ms, single repeat). Can also use a tempo-synced quarter-note delay tucked low for modern country.

### Fiddle / Mandolin / Banjo
- These bright, transient-heavy instruments need careful EQ to avoid harshness
- Dynamic EQ or Soothe2 to tame resonances around 2-5kHz
- Light compression to smooth performance dynamics
- These instruments often need a bit of reverb to sit in the mix comfortably
- Pan to create a "band on a stage" image — fiddle on one side, steel on the other

### Reference Tracks
- Chris Stapleton — *Traveller* (raw, dynamic, organic production)
- Kacey Musgraves — *Golden Hour* (modern country-pop crossover, spacious production)
- Tyler Childers — *Purgatory* (Americana-leaning, natural room sound)
- Zach Bryan — *American Heartbreak* (stripped-back, vocal-forward)
- Morgan Wallen — *Dangerous* (modern Nashville production, polished but organic)

---

## Bus Processing Chains

### Drum Bus Chain
1. SSL G-Bus Compressor (2:1, attack 10ms, auto release, 2-4dB GR)
2. Pultec-style EQ (boost 60Hz and 10kHz for weight and air)
3. Optional: saturation (Slate VTM or Decapitator on low drive)
4. Send to parallel compression bus

### Vocal Bus Chain
1. De-esser (FabFilter Pro-DS, broadband mode, catching the worst offenders)
2. Gentle compression (LA-2A style, 2-3dB GR for consistency across lead + BVs)
3. Tonal EQ (presence boost, air shelf)
4. Optional: Soothe2 for any remaining harshness across the combined vocal stack

### Mix Bus Chain
1. Analog-style EQ — very broad, gentle moves (+/- 1dB): maybe a low shelf boost at 80Hz, a gentle dip at 300Hz, a high shelf boost at 10kHz
2. Glue compression — SSL G-type, ratio 2:1, slowest attack (30ms), auto release, 1-2dB of gain reduction MAX. This should be almost invisible.
3. Saturation — Slate VTM or similar tape emulation, just enough to add cohesion (you should barely hear a difference when bypassing)
4. If self-mastering: limiter (FabFilter Pro-L 2) set to -1.0dBTP ceiling, targeting -14 LUFS integrated

### Mastering Chain (Full)
1. Linear-phase EQ (corrective, broad strokes only)
2. Multiband compression (FabFilter Pro-MB or Ozone, 1-2dB per band max)
3. Stereo imaging check (Ozone Imager — mono below 200Hz if not already)
4. Saturation (optional — tape emulation for cohesion)
5. Limiter (Pro-L 2: Modern style algorithm, -1.0dBTP ceiling, target -14 LUFS for streaming)
6. Metering: check LUFS (integrated), true peak, stereo correlation, frequency balance
