import socket

HOST = '127.0.0.1'  # Alamat IP server (harus sama dengan yang di server.py)
PORT = 65432        # Port server (harus sama dengan yang di server.py)

# Membuat objek socket
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    
    pesan_kirim = "Halo server, ini adalah pesan dari client!"
    
    s.sendall(pesan_kirim.encode('utf-8')) # .encode('utf-8') mengubah string menjadi data byte
    print(f"Pesan terkirim ke server: '{pesan_kirim}'")
    
    data = s.recv(1024) # Menerima balasan dari server (maksimal 1024 byte)

pesan_diterima = data.decode('utf-8') # .decode('utf-8') mengubah data byte menjadi string
print(f"Balasan dari server: '{pesan_diterima}'")

