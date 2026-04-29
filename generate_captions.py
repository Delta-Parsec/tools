"""
Generates an SRT subtitle file from an mp3 using OpenAI Whisper (local, free, no account needed).
Saves the SRT alongside the mp3 with the same base name.

Usage: python3 generate_captions.py <path-to-mp3>
"""
import sys, os

if len(sys.argv) < 2:
    print("Usage: python3 generate_captions.py <path-to-mp3>")
    sys.exit(1)

mp3_path = os.path.expanduser(sys.argv[1])

if not os.path.exists(mp3_path):
    print(f"File not found: {mp3_path}")
    sys.exit(1)

try:
    import whisper
except ImportError:
    print("openai-whisper is not installed. Run: pip3 install openai-whisper")
    sys.exit(1)

output_dir = os.path.dirname(mp3_path)
base_name = os.path.splitext(os.path.basename(mp3_path))[0]
srt_path = os.path.join(output_dir, base_name + ".srt")

print(f"Loading Whisper model...")
model = whisper.load_model("small")

print(f"Transcribing {os.path.basename(mp3_path)}...")
result = model.transcribe(mp3_path)

# Write SRT manually from segments
with open(srt_path, "w") as f:
    for i, segment in enumerate(result["segments"], start=1):
        start = segment["start"]
        end = segment["end"]

        def fmt(seconds):
            h = int(seconds // 3600)
            m = int((seconds % 3600) // 60)
            s = int(seconds % 60)
            ms = int((seconds % 1) * 1000)
            return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

        f.write(f"{i}\n")
        f.write(f"{fmt(start)} --> {fmt(end)}\n")
        f.write(f"{segment['text'].strip()}\n\n")

print(f"SRT saved to {srt_path}")
