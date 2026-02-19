# ==========================================================
# LATIHAN 2: SIMULASI DIGITALISASI SINYAL
# Nama File: latihan2.py
# ==========================================================

import numpy as np
import matplotlib.pyplot as plt

print("=== LATIHAN 2: SIMULASI SAMPLING & KUANTISASI ===")

def simulate_digitization(freq=1.0, duration=2.0, sampling_rate=10, quantization_levels=4):
    """
    Simulasi perubahan sinyal analog ke digital.
    """
    
    print(f"\nPARAMETER SIMULASI:")
    print(f"- Frekuensi Sinyal : {freq} Hz")
    print(f"- Sampling Rate    : {sampling_rate} Hz (Sample per detik)")
    print(f"- Level Kuantisasi : {quantization_levels} Levels (Bit Depth)")

    # 1. ANALOG SIGNAL (Sinyal Kontinu - High Resolution)
    t_analog = np.linspace(0, duration, 1000)
    y_analog = np.sin(2 * np.pi * freq * t_analog)

    # 2. SAMPLING (Diskrit dalam Waktu)
    num_samples = int(duration * sampling_rate)
    t_sampled = np.linspace(0, duration, num_samples)
    y_sampled = np.sin(2 * np.pi * freq * t_sampled)

    # 3. QUANTIZATION (Diskrit dalam Amplitudo)
    y_normalized = (y_sampled + 1) / 2
    
    max_level_val = quantization_levels - 1
    y_discrete_int = np.round(y_normalized * max_level_val)
    
    y_quantized = (y_discrete_int / max_level_val) * 2 - 1

    # VISUALISASI
    plt.figure(figsize=(14, 6))

    # Plot 1: Proses Sampling (Titik-titik pengambilan)
    plt.subplot(1, 2, 1)
    plt.plot(t_analog, y_analog, label='Sinyal Asli (Analog)', color='lightgray', linewidth=2)
    plt.stem(t_sampled, y_sampled, linefmt='b-', markerfmt='bo', basefmt='r-', label='Titik Sample')
    plt.title(f'1. Proses Sampling\n(Rate: {sampling_rate} Hz)')
    plt.xlabel('Waktu (detik)')
    plt.ylabel('Amplitudo')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Plot 2: Hasil Digital (Kotak-kotak)
    plt.subplot(1, 2, 2)
    plt.plot(t_analog, y_analog, label='Sinyal Asli', color='lightgray', linestyle='--')

    plt.step(t_sampled, y_quantized, where='mid', label='Sinyal Digital', color='red', linewidth=2)
    
    plt.title(f'2. Hasil Digitalisasi\n(Bit Depth: {quantization_levels} Levels)')
    plt.xlabel('Waktu (detik)')
    plt.yticks(np.linspace(-1, 1, quantization_levels)) 
    plt.legend()
    plt.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    print("\nMenampilkan Skenario 1: Kualitas Rendah...")
    simulate_digitization(freq=1.0, duration=2.0, sampling_rate=10, quantization_levels=4)