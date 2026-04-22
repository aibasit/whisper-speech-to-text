import scipy.io.wavfile as wav
import numpy as np

try:
    rate, data = wav.read("sample.wav")
    print(f"Sample Rate: {rate} Hz")
    print(f"Data shape: {data.shape}")
    print(f"Data type: {data.dtype}")
    duration = len(data) / rate if len(data.shape) == 1 else len(data) / rate
    print(f"Duration: {duration:.2f} seconds")
    print(f"Max amplitude: {np.max(np.abs(data))}")
    print(f"Mean amplitude: {np.mean(np.abs(data))}")
    if np.max(np.abs(data)) == 0:
        print("WARNING: Audio is completely silent.")
except Exception as e:
    print(f"Error reading file: {e}")
