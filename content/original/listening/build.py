"""Build the original Mia Listening tests: script -> audio (Windows voices + ffmpeg) -> upload -> envelope.

    python build.py --site https://derival.online      # needs auth env, see ../../../workflows/content-ingest/scripts/ingest.py
    python build.py                                    # audio + envelopes only (no upload, audio url left empty)

Voices: W = Microsoft Zira (female), M = Microsoft David (male). Windows only (System.Speech), ffmpeg in PATH or C:\\ffmpeg\\bin.
Output: audio/<slug>.mp3 (gitignored) and <slug>.json envelopes for ingest.py.
"""
import argparse, base64, html, json, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[2] / "workflows" / "content-ingest" / "scripts"))
from ingest import post  # noqa: E402

VOICES = {"W": "Microsoft Zira Desktop", "M": "Microsoft David Desktop"}
FFMPEG = shutil.which("ffmpeg") or r"C:\ffmpeg\bin\ffmpeg.exe"
PS = r"""
param([string]$In, [string]$Out)
Add-Type -AssemblyName System.Speech
$lines = Get-Content -Raw -Encoding UTF8 $In | ConvertFrom-Json
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
$s.Rate = -1
$p = New-Object System.Speech.Synthesis.PromptBuilder
$p.AppendBreak([TimeSpan]::FromMilliseconds(800))
foreach ($l in $lines) {
  $p.StartVoice($l.voice); $p.AppendText($l.text); $p.EndVoice()
  $p.AppendBreak([TimeSpan]::FromMilliseconds(700))
}
$s.SetOutputToWaveFile($Out)
$s.Speak($p)
$s.Dispose()
"""


def synth(script, mp3):
    tmp = Path(tempfile.mkdtemp())
    (tmp / "tts.ps1").write_text(PS, encoding="utf-8")
    (tmp / "lines.json").write_text(json.dumps([{"voice": VOICES[s], "text": t} for s, t in script]), encoding="utf-8")
    wav = tmp / "out.wav"
    subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(tmp / "tts.ps1"), str(tmp / "lines.json"), str(wav)], check=True)
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-i", str(wav), "-ac", "1", "-ar", "22050", "-b:a", "64k", str(mp3)], check=True)
    shutil.rmtree(tmp, ignore_errors=True)


def transcript(script):
    names = {"W": "Woman", "M": "Man"}
    speakers = {s for s, _ in script}
    return "".join(f"<p>{'<b>' + names[s] + ':</b> ' if len(speakers) > 1 else ''}{html.escape(t)}</p>" for s, t in script)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site")
    a = ap.parse_args()
    (HERE / "audio").mkdir(exist_ok=True)
    for src in sorted(HERE.glob("*.src.json")):
        d = json.loads(src.read_text("utf-8"))
        slug = d["source"].split(":", 1)[1]
        mp3 = HERE / "audio" / f"{slug}.mp3"
        if not mp3.exists():
            synth(d["script"], mp3)
        block = {"type": "audio", "url": "", "transcript_html": transcript(d["script"])}
        if a.site:
            up = post(a.site, "ingest/media", {"base64": base64.b64encode(mp3.read_bytes()).decode(), "filename": f"{slug}.mp3"})
            if "id" not in up:
                sys.exit(f"upload failed for {slug}: {up}")
            block.update({"media": up["id"], "url": up["url"]})
        env = {k: d[k] for k in ("source", "title", "skill", "program", "kind", "duration_sec", "task")}
        env["content"] = {"schema_version": 2, "sections": [{"key": "p1", "title": d["title"].split("–", 1)[-1].strip(), "blocks": [block], "groups": d["groups"]}], "extra": {}}
        out = HERE / f"{slug}.json"
        out.write_text(json.dumps(env, ensure_ascii=False, indent=1), "utf-8")
        print(f"{slug}: {mp3.stat().st_size // 1024} KB audio, {block.get('url') or '(not uploaded)'}")


if __name__ == "__main__":
    main()
