import socket
import threading

# Konfigurasi Server
HOST = '127.0.0.1'
PORT = 65432

# Membuat server socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

# List untuk menyimpan koneksi client dan nama panggilan (nickname) mereka
clients = []
nicknames = []

# Fungsi untuk mengirim pesan ke semua client yang terhubung (broadcast)
def broadcast(message):
    for client in clients:
        client.send(message)

# Fungsi untuk menangani koneksi dari satu client
def handle_client(client):
    while True:
        try:
            # Menerima pesan dari client
            message = client.recv(1024)
            if message:
                broadcast(message) # Kirim pesan ke semua client
            else:
                # Jika tidak ada pesan, client terputus
                remove_client(client)
                break
        except:
            # Jika terjadi error (misal client disconnect paksa), hapus client
            remove_client(client)
            break

# Fungsi untuk menghapus client yang terputus koneksinya
def remove_client(client):
    if client in clients:
        index = clients.index(client)
        clients.remove(client)
        client.close()
        nickname = nicknames[index]
        broadcast(f'System: {nickname} telah keluar dari chat!'.encode('utf-8'))
        nicknames.remove(nickname)
        print(f"🔌 Koneksi dengan {nickname} ditutup.")

# Fungsi utama untuk menerima koneksi dari client baru
def receive_connections():
    print(f"Server chat berjalan di {HOST}:{PORT}")
    while True:
        # Menerima koneksi baru
        client, address = server.accept()
        print(f"🔌 Terhubung dengan client baru dari alamat: {str(address)}")

        # Meminta client untuk mengirimkan nickname
        client.send('NICK'.encode('utf-8'))
        nickname = client.recv(1024).decode('utf-8')
        
        # Menyimpan client dan nickname baru
        nicknames.append(nickname)
        clients.append(client)

        # Memberi tahu semua client tentang pengguna baru
        print(f"Nama panggilan client adalah {nickname}")
        broadcast(f"System: {nickname} telah bergabung ke chat!".encode('utf-Я'))
        client.send('System: Terhubung ke server!'.encode('utf-8'))

        # Membuat thread baru untuk menangani client ini
        # Setiap client akan ditangani oleh thread-nya sendiri
        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

# Memulai fungsi utama server
receive_connections()
