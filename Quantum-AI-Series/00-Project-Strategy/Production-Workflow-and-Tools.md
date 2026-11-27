# Daily Production Workflow, Deliverables SOP & Tool Stack

## 1. The 18 Mandatory Deliverables Per Episode
For every daily episode (`Day-XX`), the production package must include all 18 items stored across their respective folders:

| # | Deliverable | Target Folder |
|---|---|---|
| 1 | Video number and learning objective | `01-Research/Day-XX/` |
| 2 | Research-backed educational content + citations | `01-Research/Day-XX/` |
| 3 | Complete Hindi + English technical voiceover script | `04-Video-Scripts/Day-XX/` |
| 4 | Scene-by-scene storyboard | `05-Storyboards/Day-XX/` |
| 5 | On-screen text content for every scene | `05-Storyboards/Day-XX/` |
| 6 | AI image-generation prompts for every visual | `06-Image-Prompts/Day-XX/` |
| 7 | AI video-generation prompts for animations | `07-Video-Prompts/Day-XX/` |
| 8 | Scientific diagrams and illustrations (specs + code) | `06-Image-Prompts/Day-XX/` & `09-Generated-Assets/Day-XX/Diagrams/` |
| 9 | Camera movement and transition instructions | `05-Storyboards/Day-XX/` |
| 10 | Voiceover delivery instructions | `08-Voiceovers/Day-XX/` |
| 11 | Background music and sound effect suggestions | `10-Editing/Day-XX/` |
| 12 | Complete editing timeline | `10-Editing/Day-XX/` |
| 13 | YouTube title optimized for SEO | `12-YouTube-Metadata/Day-XX/` |
| 14 | YouTube description (with timestamps & references) | `12-YouTube-Metadata/Day-XX/` |
| 15 | Relevant keywords and tags | `12-YouTube-Metadata/Day-XX/` |
| 16 | Thumbnail design prompt | `11-Thumbnails/Day-XX/` |
| 17 | Pinned comment and audience engagement question | `12-YouTube-Metadata/Day-XX/` |
| 18 | One 30–60s Short-form video package | `12-YouTube-Metadata/Day-XX/` (or `04-Video-Scripts/Day-XX/`) |

---

## 2. Capabilities & Transparent Tool Workflow
Because AI agent environments have specific capabilities and boundaries, here is the honest breakdown of what is generated directly here vs what requires external tools:

| Production Step | Direct Agent Capability | Recommended External Tool / Alternative Workflow |
|---|---|---|
| **Research, Scripts, Storyboards, Prompts, Metadata** | **100% Supported** directly in markdown/code files | Review & approve in this workspace |
| **Concept Images & Thumbnail Backgrounds** | **Supported** via `image-generator` subagent (on request per episode) | Midjourney v6+, Flux Pro, Imagen 3, or Ideogram (great for text-free backgrounds) |
| **Scientific Diagrams & Quantum Circuits** | **Supported** via clean SVG/Python (`matplotlib`, `qiskit`, `manim`) scripts written here | Manim Community (3Blue1Brown-style math/physics animations), Quirk, IBM Quantum Composer, Figma |
| **AI Video / Motion Clips** | **Not natively rendered** into MP4 here | Runway Gen-3/Gen-4, Kling, Veo, Pika, or Luma Dream Machine using our `07-Video-Prompts/` |
| **Hindi + English Voiceover (Audio)** | **Not natively synthesized** into WAV/MP3 here | Human mic recording (best trust!) or ElevenLabs Multilingual v2 / Google Cloud TTS / Murf AI using `08-Voiceovers/` |
| **Final Video Assembly & Rendering** | **Not rendered** here (and `ffmpeg` is not currently installed locally) | DaVinci Resolve (free & pro), Adobe Premiere Pro, or CapCut Desktop using `10-Editing/` timeline |

---

## 3. Recommended Daily Execution Sequence (Per Episode)
1. **Phase A — Knowledge & Script (`~60 min`):** Verify facts in `01-Research/` → write natural Hinglish narration in `04-Video-Scripts/` → map scenes in `05-Storyboards/`.
2. **Phase B — Prompts & Diagrams (`~45 min`):** Draft visual prompts in `06-Image-Prompts/` and `07-Video-Prompts/`, plus generate vector/Manim/Qiskit diagrams.
3. **Phase C — Asset Generation (`~60 min`):** Generate visuals & animations into `09-Generated-Assets/Day-XX/`, record/synthesize voiceover using `08-Voiceovers/`.
4. **Phase D — Edit & Package (`~90 min`):** Assemble in NLE following `10-Editing/`, export main MP4 + Short MP4 to `13-Published-Videos/Day-XX/`, design thumbnail from `11-Thumbnails/`, upload with `12-YouTube-Metadata/`.
5. **Phase E — Track:** Update `Master-Tracker.md` and `Master-Tracker.csv` with status and published URL.
