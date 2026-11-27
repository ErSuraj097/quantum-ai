#!/usr/bin/env python3
"""Generate Day 01 Hindi+English neural voiceovers (via edge-tts, zero API key)
and a warm ambient documentary BGM track (pure Python synthesis), converting all audio
to 48 kHz WAV for exact scene-by-scene matching in assemble_day01_matched_video.py.
"""

import asyncio
import math
import struct
import subprocess
import wave
from pathlib import Path

import edge_tts
import imageio_ffmpeg

BASE_DIR = Path(__file__).resolve().parent.parent
AUD_DIR = BASE_DIR / "09-Generated-Assets" / "Day-01" / "Audio"
SCENES_HI_DIR = BASE_DIR / "08-Voiceovers" / "Day-01" / "scenes_hi"
FFMPEG_BIN = imageio_ffmpeg.get_ffmpeg_exe()
VOICE = "hi-IN-MadhurNeural"
RATE = "-4%"

SCENES_HI = {
    "01": (
        "आज दुनिया के सबसे बड़े supercomputers एक second में billion-billion calculations कर सकते हैं। "
        "Weather forecast से लेकर ChatGPT जैसे massive AI models तक, सब कुछ classical computers चला रहे हैं। "
        "लेकिन अगर मैं आपसे कहूँ, कि एक छोटा सा molecule, सिर्फ कुछ atoms और electrons का system, "
        "दुनिया के सबसे powerful supercomputer को भी पूरी तरह simulate करने में घुटने टेकने पर मजबूर कर सकता है?"
    ),
    "02": (
        "यही वह सवाल था जहाँ से Quantum Computing का जन्म हुआ। "
        "लेकिन internet पर आज Quantum Computing और Quantum AI को लेकर जितनी hype है, उतना ही confusion भी है। "
        "कोई कहता है यह आपके laptop को replace कर देगा। कोई कहता है यह AI को रातों-रात जादुई बना देगा। "
        "आज, Day 1 में, हम बिना किसी sci-fi hype के, बिल्कुल zero से समझेंगे, "
        "Quantum Computing आखिर है क्या, क्यों बनाई गई, और क्या यह सच में काम करती है?"
    ),
    "03": (
        "नमस्ते और welcome है Quantum AI: From Zero to Advanced के Day 1 में। "
        "अगले 60 दिनों में हम हर रोज़ एक step आगे बढ़ेंगे, बिल्कुल zero intuition से लेकर qubits, quantum gates, maths, Qiskit coding, "
        "और finally Quantum AI के real projects तक। आपका background चाहे arts हो, commerce हो, या engineering, आपको बस curiosity चाहिए। "
        "आज के video में हम तीन clear सवालों के जवाब ढूँढेंगे। "
        "पहला, classical computers आखिर किस चीज़ में फँस जाते हैं? "
        "दूसरा, quantum computer असल में क्या होता है, और क्या नहीं होता? "
        "और तीसरा, आज हम reality में कहाँ खड़े हैं, क्या proven science है, क्या research है, और क्या सिर्फ future possibility? "
        "चलिए, 1981 की एक कहानी से शुरू करते हैं।"
    ),
    "04": (
        "साल 1981. Nobel Prize winning physicist Richard Feynman एक conference में एक बहुत सीधा, लेकिन गहरा सवाल उठाते हैं। "
        "वह कहते हैं, जब हम nature को atomic level पर देखते हैं, जैसे एक chemical reaction, एक battery material, या एक दवाई का molecule, "
        "तो वहाँ classical physics के नियम नहीं चलते। वहाँ चलती है Quantum Mechanics। "
        "मान लीजिए आपको एक normal cricket ball की motion calculate करनी है। आप उसकी position और speed लिख लेते हैं, काम हो गया। "
        "लेकिन quantum दुनिया में particles, जैसे electrons, सिर्फ एक fixed जगह पर नहीं बैठे होते। "
        "वे एक दूसरे के साथ quantum states के एक complex network में जुड़े होते हैं। "
        "जैसे-जैसे आप atoms और electrons बढ़ाते हैं, उनकी possible quantum relationships linearly नहीं बढ़तीं, वे exponentially फट जाती हैं। "
        "एक particle के लिए कुछ numbers. दस particles के लिए हज़ार से ज़्यादा। "
        "और सिर्फ 50 से 60 strongly interacting quantum states को exact store करने के लिए classical supercomputers की पूरी memory कम पड़ने लगती है। "
        "इसीलिए Feynman ने अपने famous 1982 paper में लिखा, "
        "Nature isn't classical, dammit, and if you want to make a simulation of nature, you'd better make it quantum mechanical. "
        "यानी अगर आपको nature को समझना है, तो आपको एक ऐसा computer चाहिए जो खुद nature के quantum rules पर काम करे।"
    ),
    "05": (
        "तो simple शब्दों में, Quantum Computer क्या है? "
        "आपका laptop, phone, या supercomputer, ये सब Classical Computers हैं। "
        "इनके अंदर billions of tiny switches होते हैं जिनको transistors कहते हैं। हर switch एक वक़्त पर या तो 0 होता है या 1। "
        "चाहे आप video edit करें या AI train करें, नीचे सब कुछ 0 और 1 की binary language है। "
        "Quantum computer इस तरह के transistor switches पर नहीं चलता। "
        "इसके अंदर information store करने के लिए Qubits, यानी Quantum Bits, use होते हैं। "
        "Qubit कोई software trick नहीं है। यह एक real physical quantum system होता है, "
        "जैसे एक tiny superconducting circuit जिसे minus 273 degree Celsius के बिल्कुल करीब ठंडा किया गया हो, "
        "या एक single atom जिसे vacuum में lasers से पकड़ा गया हो।"
    ),
    "06": (
        "अब ध्यान से सुनिए, यहाँ सबसे बड़ा myth आता है। "
        "बहुत लोग कहते हैं, classical bit सिर्फ 0 या 1 होता है, लेकिन qubit एक साथ 0 और 1 दोनों हो जाता है, इसलिए वह सारे answers एक साथ try कर लेता है। "
        "यह बात अधूरी और misleading है। "
        "Quantum computer हर answer को brute-force try करके magic से सही answer नहीं निकालता। "
        "Instead, यह quantum physics के तीन phenomena use करता है। "
        "पहला, Superposition: qubit की state को waves की तरह probability amplitudes में represent किया जा सकता है। "
        "दूसरा, Entanglement: multiple qubits एक दूसरे से इतनी गहराई से correlate हो सकते हैं कि एक को बिना दूसरे के describe नहीं किया जा सकता। "
        "और तीसरा, Quantum Interference: जैसे पानी या sound की waves एक दूसरे को amplify या cancel कर सकती हैं, "
        "quantum algorithms गलत answers के paths को cancel करते हैं और सही answer की probability को amplify करते हैं। "
        "जब आप end में quantum computer को measure करते हैं, तो आपको हमेशा एक normal 0 या 1 ही मिलता है, "
        "लेकिन सही answer आने का chance बहुत ज़्यादा हो चुका होता है।"
    ),
    "07": (
        "अब एक ज़रूरी reality check। क्या आने वाले 10 सालों में आपके desk पर रखा laptop हट कर उसकी जगह एक quantum computer आ जाएगा? बिल्कुल नहीं। "
        "सोचिए GPU के बारे में। आज हर gamer या AI engineer GPU use करता है। लेकिन क्या GPU ने CPU को खत्म कर दिया? नहीं। "
        "GPU सिर्फ specific parallel matrix tasks के लिए co-processor है। "
        "बिल्कुल वैसे ही, Quantum Computer एक specialized accelerator है। "
        "Video streaming, spreadsheets, web apps, databases, इन सब के लिए classical computers हमेशा best रहेंगे। "
        "Quantum computers सिर्फ specific mathematical problems में shine करते हैं, "
        "जैसे molecules और materials simulate करना, Shor's algorithm के ज़रिए huge numbers को factor करना, "
        "या कुछ structured search और optimization problems।"
    ),
    "08": (
        "और आज के hardware की हालत क्या है? "
        "आज IBM, Google, Quantinuum और कई research labs के पास real quantum processors हैं, "
        "जिन्हें आप और मैं cloud के through use भी कर सकते हैं, जो हम Module 4 में खुद code करके देखेंगे। "
        "लेकिन इन्हें NISQ era devices कहते हैं, Noisy Intermediate-Scale Quantum, यह term physicist John Preskill ने 2018 में दिया। "
        "इसका मतलब है, आज के qubits बहुत sensitive और noisy होते हैं। "
        "हल्का सा temperature change, electromagnetic wave, या vibration उनकी quantum state बिगाड़ देता है, जिसे Decoherence कहते हैं। "
        "इसलिए आज के quantum computers में error-free scale achieve करने के लिए Quantum Error Correction पर दुनिया भर में intense research चल रही है।"
    ),
    "09": (
        "अब आते हैं इस series के main title पर: Quantum AI। "
        "जब लोग Quantum AI सुनते हैं, तो अक्सर सोचते हैं कि बस ChatGPT को एक quantum chip पर डाल दो और वह हज़ार गुना तेज़ हो जाएगा। "
        "यह सच नहीं है। "
        "असली research में Quantum और AI का रिश्ता दो तरफ़ से देखा जाता है। "
        "पहला, AI for Quantum: आज के researchers classical Machine Learning use कर रहे हैं quantum chips को calibrate करने, "
        "noise control करने, और error correction improve करने के लिए। यह already हो रहा है। "
        "दूसरा, Quantum for AI, यानी Quantum Machine Learning: क्या quantum circuits कुछ machine learning tasks, "
        "जैसे kernel methods, optimization, या quantum data analysis में classical computers से better perform कर सकते हैं? "
        "यहाँ scientists बहुत honest हैं। कुछ mathematical settings में theoretical advantages दिखे हैं, "
        "लेकिन real-world large datasets पर data loading bottleneck, noise, और barren plateaus जैसे बड़े challenges अभी solve नहीं हुए हैं। "
        "इसलिए इस पूरी 60-day series में हम हर topic पर clearly mark करेंगे, क्या Established Science है, क्या Active Research है, और क्या Future Possibility है।"
    ),
    "10": (
        "तो चलिए आज के 3 key takeaways lock करते हैं। "
        "पहला, Why Quantum? Classical computers atomic और quantum systems को exact simulate करने में exponentially struggle करते हैं, यहीं से Feynman का quantum computing idea आया। "
        "दूसरा, How It Works? Quantum computers transistors के बजाय qubits use करते हैं, superposition, entanglement और interference के ज़रिए specific problems solve करने के लिए। "
        "तीसरा, Reality Check: ये laptops replace नहीं करेंगे, और Quantum AI अभी एक active research frontier है, जादू नहीं। "
        "आज का Comment Challenge: नीचे comment में लिखिए, आपके हिसाब से Quantum Computing सबसे पहले किस real-world field को बदल सकती है, "
        "Medicine and Chemistry, Cybersecurity, या Artificial Intelligence, और क्यों? "
        "और कल Day 2 में हम अपने laptop के CPU और एक Quantum Processor को side-by-side खोल कर देखेंगे, "
        "कि दोनों के अंदर काम करने का तरीका बिल्कुल अलग कैसे होता है। "
        "Playlist को bookmark कर लीजिए, channel subscribe कीजिए, और मिलते हैं Day 2 में। नमस्ते।"
    ),
}

SHORT_HI = (
    "Internet पर 90 percent videos कहते हैं कि Quantum Computer सारे answers एक साथ try करके सही answer निकाल लेता है। यह गलत है! "
    "हाँ, qubits में Superposition होता है, लेकिन अगर आप उन्हें बिना सोचे measure करोगे, तो आपको सिर्फ एक random 0 या 1 मिलेगा, कोई जादू नहीं! "
    "असली power आती है Quantum Interference से। एक smart quantum algorithm गलत answers की waves को cancel करता है, और सही answer की wave को amplify करता है। "
    "पूरी 60-Day Quantum AI Series आज से शुरू हो गई है। Day 1 का full video नीचे Related Video में देखें!"
)


def generate_ambient_bgm(out_wav: Path, duration_sec: float = 48.0, sample_rate: int = 48000) -> None:
    """Synthesize a clean, seamless ambient scientific documentary pad WAV."""
    total_samples = int(duration_sec * sample_rate)
    # Soft C-minor 9th harmonic frequencies (C2, G2, Eb3, Bb3, D4)
    freqs = [65.41, 98.00, 155.56, 233.08, 293.66]
    amps = [0.26, 0.20, 0.14, 0.10, 0.07]

    frames = bytearray()
    fade_len = int(2.0 * sample_rate)
    for i in range(total_samples):
        t = i / sample_rate
        # Gentle breathing LFO
        lfo = 0.85 + 0.15 * math.sin(2 * math.pi * t / 12.0)
        val = 0.0
        for idx, (f, a) in enumerate(zip(freqs, amps)):
            detune = 1.0 + 0.0012 * math.sin(2 * math.pi * t / (16.0 + idx * 3))
            val += a * math.sin(2 * math.pi * f * detune * t)
        val *= lfo * 0.35

        # Seamless loop fade at edges
        if i < fade_len:
            val *= i / fade_len
        elif i > total_samples - fade_len:
            val *= (total_samples - i) / fade_len

        sample_l = max(-32767, min(32767, int(val * 32767)))
        sample_r = max(-32767, min(32767, int(val * 0.96 * 32767)))
        frames.extend(struct.pack("<hh", sample_l, sample_r))

    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(bytes(frames))


async def synth_to_wav(text: str, mp3_path: Path, wav_path: Path) -> None:
    """Synthesize neural TTS via edge-tts and convert to 48kHz stereo WAV."""
    comm = edge_tts.Communicate(text, VOICE, rate=RATE)
    await comm.save(str(mp3_path))
    subprocess.run(
        [FFMPEG_BIN, "-y", "-i", str(mp3_path), "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(wav_path)],
        check=True,
        capture_output=True,
    )
    mp3_path.unlink(missing_ok=True)


async def main() -> None:
    AUD_DIR.mkdir(parents=True, exist_ok=True)
    SCENES_HI_DIR.mkdir(parents=True, exist_ok=True)

    print(f"=== Generating Neural Hindi+English Voiceovers ({VOICE}) ===")
    for sid, text in SCENES_HI.items():
        (SCENES_HI_DIR / f"scene_{sid}_hi.txt").write_text(text + "\n", encoding="utf-8")
        mp3_tmp = AUD_DIR / f"VO-Scene-{sid}.mp3"
        wav_out = AUD_DIR / f"VO-Scene-{sid}.wav"
        await synth_to_wav(text, mp3_tmp, wav_out)
        print(f"  Generated {wav_out.name}")

    (SCENES_HI_DIR / "short_01_hi.txt").write_text(SHORT_HI + "\n", encoding="utf-8")
    await synth_to_wav(SHORT_HI, AUD_DIR / "VO-Short-01.mp3", AUD_DIR / "VO-Short-01.wav")
    print("  Generated VO-Short-01.wav")

    bgm_wav = AUD_DIR / "Day-01-BGM-Main.wav"
    generate_ambient_bgm(bgm_wav)
    print(f"  Generated {bgm_wav.name}")


if __name__ == "__main__":
    asyncio.run(main())
