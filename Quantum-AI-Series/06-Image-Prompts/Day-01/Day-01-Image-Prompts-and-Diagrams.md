# Day 01 — AI Image Generation Prompts & Scientific Diagrams

**Style Consistency Prefix (Prepend or keep consistent across Midjourney / Flux / Imagen):**  
`cinematic scientific documentary aesthetic, deep space black #050814 and navy blue #0B132B background, crisp electric cyan #00D4FF and subtle quantum violet #8B5CF6 rim lighting, clean minimalist composition, ultra-detailed photorealistic 3D scientific visualization, 16:9 widescreen, no random floating gibberish text --ar 16:9`

---

## 1. AI Image Generation Prompts (Per Visual Scene)

### IMG-01 (Scene 1 — Supercomputer to Quantum Molecule)
> **Prompt:** `Photorealistic modern supercomputer server hall in dark navy lighting with subtle amber and cyan status LEDs, atmospheric depth of field, foreground transitioning to a translucent holographic visualization of a caffeine molecule with soft glowing electric cyan electron probability clouds, scientific documentary film still, ultra-clean composition, 8k, no text --ar 16:9`

### IMG-02 (Scene 2 — Quiet Lab Silhouette / Myth Shatter)
> **Prompt:** `Dramatic wide shot of a quiet dark physics laboratory, a golden chandelier-style quantum dilution refrigerator suspended inside a sleek glass vacuum chamber, soft electric blue #00D4FF and violet #8B5CF6 ambient lighting against deep black #050814 shadows, minimal realistic scientific photography look, 8k, no text --ar 16:9`

### IMG-03 (Scene 5 — Feynman 1981 Chalkboard Inspiration)
> **Prompt:** `Atmospheric vintage 1980s university physics lecture room chalkboard softly illuminated by warm tungsten spotlight, dark slate board with subtle clean mathematical wave sketches and faint chalk dust, shallow depth of field, documentary cinematography, moody contrast, no readable watermark --ar 16:9`

### IMG-04 (Scene 6A — Silicon CPU Transistor Macro)
> **Prompt:** `Extreme macro 3D scientific render of a modern silicon microprocessor die, intricate microscopic copper and gold transistor pathways glowing warm amber #F59E0B on dark obsidian silicon, precision engineering aesthetic, crisp depth of field, no text --ar 16:9`

### IMG-05 (Scene 6B — Superconducting Quantum Chip Macro)
> **Prompt:** `Extreme macro photorealistic render of a superconducting quantum processor chip mounted on a gold-plated oxygen-free copper sample holder, tiny niobium resonators glowing subtly with electric cyan #00D4FF microwave pulses, deep black #050814 background, scientific documentary look, no text --ar 16:9`

### IMG-06 (Scene 7 — Quantum Wave Interference Concept)
> **Prompt:** `Minimalist 3D physics visualization of two concentric circular waves intersecting on a dark mirror-like quantum plane (#050814), bright constructive interference peak glowing electric cyan #00D4FF at the center while outer ripples cancel into deep quantum violet #8B5CF6 shadows, clean geometric scientific art, no text --ar 16:9`

### IMG-07 (Scene 9 — Dilution Refrigerator & Cryogenic Cooling)
> **Prompt:** `Vertical detail photograph-style 3D render of a multi-stage golden dilution refrigerator cryostat with layered gold-plated copper plates and coaxial microwave cables descending from top to bottom, subtle frost vapor and cool blue ambient light at the lowest 15 millikelvin mixing chamber stage, ultra-realistic scientific hardware, no text --ar 16:9`

### IMG-08 (Scene 10 — Quantum AI Two-Way Bridge)
> **Prompt:** `Abstract clean 3D geometric diagram background on deep navy #0B132B, left side showing structured warm amber neural network nodes feeding control pulses toward a central glowing cyan quantum processor sphere, right side showing quantum wave vectors feeding into a clean glass prism, minimalist scientific illustration, no text --ar 16:9`

---

## 2. Scientific Diagrams & Illustrations (Vector / Manim / SVG Blueprints)

*Note: Exact math and labeled diagrams should NEVER be left to diffusion image generators (which hallucinate symbols). Render the 4 diagrams below using SVG, Figma, Matplotlib, or Manim.*

### DIAG-01 (Scene 4) — 60-Day Series Progress Roadmap
- **Type:** Clean horizontal node timeline (`M1` through `M6`).
- **Layout:** `Day 01` highlighted in Electric Cyan `#00D4FF` pulse ring; remaining 5 modules muted in `#94A3B8` on `#0B132B` track.

### DIAG-02 (Scene 5) — Exponential Scaling Graph ($N$ vs $2^N$)
- **Type:** 2D Cartesian plot rendered in Manim / Matplotlib.
- **Axes:** X-axis = Number of Quantum Particles ($n = 1 \dots 60$); Y-axis = Classical Memory Parameters Needed.
- **Curves:**
  - Classical linear scaling ($n$): flat low amber line (`#F59E0B`).
  - Quantum state space ($2^n$): sharp cyan curve (`#00D4FF`) rising past labeled milestone markers (`n=10 → 1,024`, `n=30 → 1 Billion+`, `n=50 → ~10¹⁵ Petabytes`).

### DIAG-03 (Scene 8) — Heterogeneous Computing Architecture (CPU + GPU + QPU)
```mermaid
flowchart LR
    U["User / Application Task"] --> R{"Task Type?"}
    R -->|"Web, Video, Databases, Standard AI"| C["CPU / GPU (Classical Processor)"]
    R -->|"Molecular Simulation, Factoring, QML Research"| Q["Control Electronics → QPU (Quantum Co-Processor)"]
    Q -->|"Classical Readout (0s & 1s)"| C
```
- **Color Coding:** Classical nodes in Warm Amber `#F59E0B`; Quantum QPU node in Electric Cyan `#00D4FF` with Violet `#8B5CF6` wave border.

### DIAG-04 (Scene 10) — The Two Directions of Quantum AI
- **Left Panel (`Established / Active`):** `Classical AI → Quantum Hardware` (automated qubit calibration, noise characterization, error decoding).
- **Right Panel (`Active Research / Future`):** `Quantum Circuits → Machine Learning` (quantum kernels, variational circuits) with 3 explicit challenge badges underneath: `Noise (NISQ)`, `Data Loading Bottleneck`, `Barren Plateaus`.
