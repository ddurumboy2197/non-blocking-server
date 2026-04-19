import socket
import select

# Server porti
PORT = 12345

# Server socketi yaratish
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('localhost', PORT))
server_socket.listen(5)

# Clientlar ro'yxati
clients = []

while True:
    # Select funksiyasi yordamida clientlar ro'yxatidan faol bo'lgan clientlarni topish
    readable, writable, errored = select.select(clients + [server_socket], [], [], 0)

    # Yangi client kelayotganligini tekshirish
    if server_socket in readable:
        client_socket, address = server_socket.accept()
        clients.append(client_socket)
        print(f"Yangi client keldi: {address}")

    # Faol bo'lgan clientlarni tekshirish
    for client in readable:
        if client == server_socket:
            continue

        # Clientdan ma'lumot olish
        data = client.recv(1024)
        if data:
            print(f"Clientdan ma'lumot olingan: {data.decode()}")
            # Clientga javob berish
            client.sendall(data)
        else:
            # Clientni ro'yxatdan olib tashlash
            clients.remove(client)
            client.close()
```

Kodda quyidagilar amalga oshiriladi:

1. Server porti 12345 ga qo'yiladi.
2. Server socketi yaratiladi va localhost porti 12345 ga bog'lanadi.
3. Server socketi 5 ta clientga qarshi ochiq qoladi.
4. `select` funksiyasi yordamida faol bo'lgan clientlarni topadi.
5. Yangi client kelayotganligini tekshiradi va uni ro'yxatga qo'shadi.
6. Faol bo'lgan clientlardan ma'lumot olib, ularga javob beradi.
7. Clientdan ma'lumot olinmaguncha, clientni ro'yxatdan olib tashlaydi va uni yopadi.
