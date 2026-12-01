import socket, time

with socket.socket() as s:
    s.bind(("0.0.0.0", 65432)); s.listen()
    while True:
        c, _ = s.accept()
        if d := c.recv(1024): time.sleep(3); c.sendall(f"Recibido: {d.decode()}".encode())
        c.close()
