import socket
import threading

# Meminta pengguna memasukkan nama panggilan (nickname)
nickname = input("Pilih nama panggilan Anda: ")

# Membuat client socket dan menghubungkannya ke server
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 65432))

# Fungsi untuk menerima pesan dari server secara terus-menerus
def receive_messages():
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            if message == 'NICK':
                # Jika server meminta nickname, kirimkan nickname
                client.send(nickname.encode('utf-8'))
            else:
                # Tampilkan pesan dari server
                print(message)
        except:
            # Jika terjadi error (koneksi terputus), hentikan program
            print("Terjadi kesalahan! Koneksi terputus.")
            client.close()
            break

# Fungsi untuk mengirim pesan ke server secara terus-menerus
def send_messages():
    while True:
        message_text = input('') # Tunggu input dari pengguna
        message = f'{nickname}: {message_text}'
        try:
            client.send(message.encode('utf-8'))
        except:
            print("Gagal mengirim pesan. Pastikan server berjalan.")
            break

# Membuat dan memulai thread untuk menerima pesan
receive_thread = threading.Thread(target=receive_messages)
receive_thread.start()

# Membuat dan memulai thread untuk mengirim pesan
send_thread = threading.Thread(target=send_messages)
send_thread.start()
