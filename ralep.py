import time
import sys
nama = "Ralip Pranaja Violincello"
nim = "1202407013"
jurusan = "Informatika"
universitas = "Universitas Muhammadiyah PKU Surakarta"
hobi = "MABAR ROBLOX"
cita_cita = "MENGUASAI DUNIA"
def ketik(teks, jeda=0.03):
    """Menampilkan teks seolah sedang diketik."""
    for char in teks:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(jeda)
    print()
ketik("===== BIODATA DIRI =====", 0.05)
time.sleep(0.5)
ketik(f"Nama        : {nama}")
ketik(f"NIM         : {nim}")
ketik(f"Jurusan     : {jurusan}")
ketik(f"Universitas : {universitas}")
ketik(f"Hobi        : {hobi}")
ketik(f"Cita-cita   : {cita_cita}")