import tkinter as tk
from socket import *
from threading import Thread

HOST = input("Server IP: ")
PORT = 33000
BUFSIZ = 1024

client_socket = socket(AF_INET, SOCK_STREAM)
try:
    client_socket.connect((HOST, PORT))
except ConnectionRefusedError:
    print("Error: Could not connect to server. Make sure the server is running.")
    exit()


def receive():

    while True:

        try:
            msg = client_socket.recv(BUFSIZ).decode("utf8")
            messages.insert(tk.END, msg)

        except Exception:
            break


def send(event=None):

    msg = entry_text.get()

    try:
        client_socket.send(
            bytes(msg, "utf8")
        )
    except Exception:
        print("Error: Could not send message. Connection lost.")
        root.quit()
        return

    entry_text.set("")

    if msg == "{quit}":
        client_socket.close()
        root.quit()


def on_close():

    entry_text.set("{quit}")
    send()


root = tk.Tk()
root.title("Chat Client")

frame = tk.Frame(root)
frame.pack()

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

messages = tk.Listbox(
    frame,
    width=60,
    height=20,
    yscrollcommand=scrollbar.set
)

messages.pack(side=tk.LEFT)

entry_text = tk.StringVar()

entry = tk.Entry(
    root,
    textvariable=entry_text,
    width=50
)

entry.pack()

entry.bind("<Return>", send)

button = tk.Button(
    root,
    text="Send",
    command=send
)

button.pack()

root.protocol(
    "WM_DELETE_WINDOW",
    on_close
)

receive_thread = Thread(target=receive)
receive_thread.daemon = True
receive_thread.start()

root.mainloop()