import argparse
import os
import sys
import torch
import whisper

# Add local ffmpeg bin to PATH if it exists
local_ffmpeg_bin = os.path.join(os.path.dirname(__file__), "ffmpeg", "ffmpeg-8.1-essentials_build", "bin")
if os.path.exists(local_ffmpeg_bin):
    os.environ["PATH"] += os.pathsep + local_ffmpeg_bin

# Optional: microphone support using sounddevice
try:
    import sounddevice as sd
    import numpy as np
    import scipy.io.wavfile as wav
except ImportError:
    sd = None

def transcribe_file(model, audio_path):
    result = model.transcribe(audio_path)
    return result["text"]

def record_microphone(duration=5, samplerate=16000):
    if sd is None:
        raise RuntimeError("sounddevice library not installed. Install with 'pip install sounddevice'.")
    print(f"Recording {duration}s...")
    recording = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='int16')
    sd.wait()
    return recording.squeeze()

def transcribe_microphone(model, duration):
    audio = record_microphone(duration)
    # Save temporary wav file
    temp_path = "temp_mic.wav"
    wav.write(temp_path, 16000, audio)
    text = transcribe_file(model, temp_path)
    os.remove(temp_path)
    return text

def main():
    parser = argparse.ArgumentParser(description="Transcribe audio using OpenAI Whisper")
    parser.add_argument("--model", default="base", help="Whisper model size (tiny, base, small, medium, large)")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--file", type=str, help="Path to audio file (wav, mp3, etc.)")
    group.add_argument("--mic", action="store_true", help="Use microphone for live recording")
    parser.add_argument("--duration", type=int, default=5, help="Recording duration in seconds (used with --mic)")
    args = parser.parse_args()

    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = whisper.load_model(args.model, device=device)

    if args.file:
        if not os.path.isfile(args.file):
            print(f"File not found: {args.file}", file=sys.stderr)
            sys.exit(1)
        text = transcribe_file(model, args.file)
    else:
        text = transcribe_microphone(model, args.duration)
    print("--- Transcription Result ---")
    print(text)

if __name__ == "__main__":
    main()
