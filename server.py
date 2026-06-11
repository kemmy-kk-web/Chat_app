from socket import AF_INET, socket, SOCK_STREAM
from threading import Thread

clients = {}
addresses = {}

HOST = "0.0.0.0"      # Listen on all interfaces
PORT = 33000
BUFSIZ = 1024
ADDR = (HOST, PORT)

SERVER = socket(AF_INET, SOCK_STREAM)
SERVER.bind(ADDR)


def accept_incoming_connections():
    """Accept incoming client connections."""
    while True:
        client, client_address = SERVER.accept()

        print(f"{client_address} has connected.")

        client.send(
            bytes(
                "Welcome to St. Mary's Chat!\nEnter your name:",
                "utf8"
            )
        )

        addresses[client] = client_address

        Thread(
            target=handle_client,
            args=(client,)
        ).start()


def handle_client(client):
    """Handle a single client."""

    name = client.recv(BUFSIZ).decode("utf8")

    welcome = (
        f"Welcome {name}! "
        "Type {quit} anytime to exit."
    )

    client.send(bytes(welcome, "utf8"))

    msg = f"{name} has joined the chat."

    broadcast(bytes(msg, "utf8"))

    clients[client] = name

    while True:

        try:
            msg = client.recv(BUFSIZ)

            if msg != bytes("{quit}", "utf8"):
                broadcast(msg, name + ": ")

            else:
                client.send(bytes("{quit}", "utf8"))
                client.close()

                del clients[client]

                broadcast(
                    bytes(
                        f"{name} has left the chat.",
                        "utf8"
                    )
                )

                break

        except:
            break


def broadcast(msg, prefix=""):
    """Send message to all clients."""

    for sock in clients:
        sock.send(bytes(prefix, "utf8") + msg)


if __name__ == "__main__":

    SERVER.listen(10)

    print("Server Started...")
    print(f"Listening on Port {PORT}")

    ACCEPT_THREAD = Thread(
        target=accept_incoming_connections
    )

    ACCEPT_THREAD.start()
    ACCEPT_THREAD.join()

    SERVER.close()