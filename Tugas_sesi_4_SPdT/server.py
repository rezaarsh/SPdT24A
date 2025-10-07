import socket

HOST = '127.0.0.1'  # Alamat IP localhost (artinya server berjalan di komputer yang sama)
PORT = 65432        # Port yang akan digunakan (bisa angka lain di atas 1023)

# AF_INET untuk koneksi IPv4
# SOCK_STREAM untuk koneksi TCP (yang andal dan berurutan)
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT)) # Mengikat socket ke alamat dan port yang telah ditentukan
    s.listen()
    print(f"Server mendengarkan di {HOST}:{PORT}")
    
    # conn adalah objek socket baru untuk berkomunikasi dengan client
    # addr berisi alamat IP dan port client yang terhubung
    conn, addr = s.accept()
    
    with conn:
        print(f"Terhubung dengan client dari alamat: {addr}")
        
        while True:
            data = conn.recv(1024) # Menerima data dari client (maksimal 1024 byte)
            if not data:
                break # Jika tidak ada data yang diterima, berarti client menutup koneksi
            
            pesan_diterima = data.decode('utf-8')
            print(f"Pesan dari client: {pesan_diterima}")
            
            pesan_balasan = "Konfirmasi: Pesan Anda sudah diterima oleh server."
            conn.sendall(pesan_balasan.encode('utf-8'))
            
        print("🔌 Koneksi dengan client ditutup.")
