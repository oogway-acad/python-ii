# Unit 7: Network Programming

## Learning objectives
By the end of this unit you will be able to:

1. Explain IP address, port, protocol, localhost and socket, and distinguish TCP from UDP. *(Understand)*
2. Convert between `str` and `bytes` with `encode()` and `decode()`. *(Apply)*
3. Describe the order of socket calls in a server and in a client. *(Understand)*
4. Write a daytime server and a client that reads its whole reply. *(Apply)*
5. Design a small protocol and build a client and server that handle many requests, one client after another. *(Create)*
6. Diagnose common network errors on Windows and Linux, and correct them. *(Analyse, Evaluate)*

## Before you start
You should already know:

- Functions, modules and `if __name__ == "__main__":` (Unit 2, functions and modules).
- `try`/`except`, `with`, `OSError` and the `bytes` type (Unit 3, exception and file handling).
- `f.readline()` and what it returns at the end of a file (Python I, Unit 7).
- Opening Command Prompt and running a script with `python` or `py` (Python I, Unit 1).

::: check
1. What does `f.readline()` return for an empty line in the middle of a file, and what at the end of the file?
2. In what order should you write `except OSError` and `except FileNotFoundError`, and why?
3. What does `with` do for a file if an error happens inside its block?
:::

## The big picture
The canteen bill of Unit 1 and the window of Unit 5 ran on one computer. Now the canteen keeps its prices on one computer, and a program on every hostel computer should ask for them. If a price changes, it changes in one place. eSewa, Facebook and online games work in the same way: a program on your side asks, and a program on their side answers.

This unit builds that pair of programs in small steps: first a server that only tells the time, then a canteen price server that holds a conversation. Both run on your own computer, without internet.

```mermaid
%% caption: Figure 7.1 — Concept map of Unit 7
mindmap
  root((Network programs))
    Basics
      IP address and port
      TCP and UDP
      str and bytes
    Daytime server
      bind, listen, accept
    Client and server
      Roles
      Protocol
      Complete lines
    Client program
      connect
      Refused connection
    Server program
      Many clients
      Stopping safely
```

## 7.1 Introduction
You send a message to a friend's phone. Billions of devices are connected, and your friend's phone runs many apps. How does the message reach the right device, and then the right app?

::: definition
A **network** is a group of computers that can exchange data.

An **IP address** is the number that identifies a computer on a network, for example `192.168.1.5`. IP stands for Internet Protocol.

A **port** is a number from 0 to 65535 that identifies one program or service on a computer.

A **protocol** is a set of rules that both sides follow when they communicate: who speaks first, what a message looks like and how it ends.

A **socket** is one end of a communication between two programs. In Python it is an object that your program uses to send and receive data.
:::

The IP address is the hostel building, the port is the room number, and the socket is the door through which things are passed.

```mermaid
%% caption: Figure 7.2 — An address chooses the computer, a port chooses the program
flowchart LR
  C[Client program] -->|"127.0.0.1, port 8013"| P{Which port?}
  C2[Another client] -->|"127.0.0.1, port 8020"| P
  subgraph S[Computer 127.0.0.1]
    P -->|8013| D[Daytime server]
    P -->|8020| M[Price server]
  end
```

### localhost
The address **`127.0.0.1`** always means "this same computer". Its name is **localhost**. Data sent there never leaves the machine.

```python
>>> import socket
>>> socket.gethostbyname("localhost")
'127.0.0.1'
```

In class, always use `127.0.0.1`. Nobody else can connect to your server, and it works without Wi-Fi.

### TCP and UDP
Two protocols carry most data between programs:

| Criterion | TCP (Transmission Control Protocol) | UDP (User Datagram Protocol) |
|---|---|---|
| Connection | made first, like a phone call | none, like dropping a postcard |
| Lost data | sent again | not sent again |
| Order | bytes arrive in the order sent | messages may arrive out of order |
| Form of data | a continuous stream of bytes | separate messages |
| Good for | web pages, files, payments | live voice, online games |

A payment must arrive complete, so it uses TCP. In a live call, a late sound is useless, so UDP is a good choice. All programs in this unit use TCP.

### Text must become bytes
A network carries bytes, not characters. In Unit 3, `open()` did the conversion for you. With a socket you do it yourself:

- **`text.encode("utf-8")`** turns a `str` into `bytes`. Use it before sending.
- **`data.decode("utf-8")`** turns `bytes` into a `str`. Use it after receiving.

```python
>>> "Rs 150".encode("utf-8")
b'Rs 150'
>>> b"Rs 150".decode("utf-8")
'Rs 150'
>>> b"Rs 150" == "Rs 150"
False
>>> len("मोमो"), len("मोमो".encode("utf-8"))
(4, 12)
```

Bytes and text are never equal, even when they look alike. An English letter takes 1 byte in UTF-8; each Nepali character here takes 3. Both sides must use the same encoding: that is part of the protocol.

::: {.example title="Sending text to a socket"}
`socket.socketpair()` gives two sockets that are already connected, so we can experiment in one shell.

```python
>>> import socket
>>> a, b = socket.socketpair()
>>> a.sendall("Namaste")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: a bytes-like object is required, not 'str'
>>> a.sendall("Namaste".encode("utf-8"))
>>> data = b.recv(1024)
>>> data
b'Namaste'
>>> data.decode("utf-8")
'Namaste'
>>> a.close()
>>> b.close()
```

1. **`sendall(data)`** sends bytes. A `str` gives a TypeError.
2. **`recv(1024)`** waits for data, then returns at most 1024 bytes.
3. **`decode()`** gives the text back. **`close()`** ends the use of a socket.
:::

::: try
How many characters and how many bytes does `"Tea चिया"` have in UTF-8? Step 1: `"Tea "` has 4 characters, each 1 byte. Step 2: `"चिया"` has 4 characters. Find both totals, then check with `len()`.
:::

::: misconception
"An IP address is enough to reach a program." It only finds the computer. One computer can run a web server, a database and your price server at the same time; the port says which one you want.
:::

::: keyidea
An IP address finds the computer, a port finds the program, a protocol gives the rules, and a socket sends and receives bytes, never text.
:::

::: check
1. Why does a client need both an IP address and a port?
2. Which protocol, TCP or UDP, would you choose to send exam marks to the university? Why?
3. Your friend types `127.0.0.1` on her own laptop to reach the server on yours. What goes wrong?
:::

## 7.2 A Daytime Server
What is the smallest useful server? One that says a single thing to everyone who calls, like the recorded voice that tells you the time.

::: definition
A **server** is a program that waits for other programs to connect and gives them a service. A **client** is a program that connects to a server and uses the service.

The **daytime service** is a very old and simple internet service, described in the document RFC 867 (1983): when a client connects, the server sends the current date and time as one line of text and closes the connection. Its standard port is **13**.

To **block** means to wait inside a call until something happens, as `input()` waits for the user.
:::

### Why we do not use port 13
Ports 0 to 1023 are reserved for standard services, for example 80 for web pages (HTTP). On Linux, an ordinary user may not open them: `bind()` gives a PermissionError. Windows may allow it, but another service could need the port. So choose a port **above 1023** for your own servers. We use 8013.

### The four steps of a server

| Step | Call | Telephone comparison |
|---|---|---|
| 1 | `socket.socket(socket.AF_INET, socket.SOCK_STREAM)` | buy a telephone |
| 2 | `bind((HOST, PORT))` | get a telephone number |
| 3 | `listen()` | switch it on, ready for calls |
| 4 | `accept()` | wait for a call and answer it |

`AF_INET` means ordinary (version 4) IP addresses such as `127.0.0.1`. `SOCK_STREAM` means TCP. `bind()` takes **one tuple**, so it has two pairs of brackets.

`accept()` blocks until a client connects. Then it returns two things: a **new socket** for talking to this client, and the client's address. The first socket only waits for callers; the new one does the talking.

::: {.example title="A daytime server and its client"}
Save both files in one folder. The server helps three clients and then stops.

```python
# daytime_server.py - tells the date and time to three clients
import socket
import time

HOST = "127.0.0.1"          # this computer only
PORT = 8013                 # the real daytime service uses 13

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.bind((HOST, PORT))
    server.listen()
    print("Daytime server ready on port", PORT)
    for n in range(1, 4):
        conn, address = server.accept()       # wait for a client
        with conn:
            line = time.ctime() + "\r\n"
            conn.sendall(line.encode("ascii"))
        print("Client", n, "served, from", address[0])
print("Server stopped")
```

```python
# daytime_client.py - asks the daytime server for the time
import socket

HOST = "127.0.0.1"
PORT = 8013

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    data = b""
    while True:
        part = s.recv(1024)
        if part == b"":             # the server has closed
            break
        data += part
print("Server says:", data.decode("ascii").strip())
```

Terminal 1, running `daytime_server.py` (the client was run three times):

```text
Daytime server ready on port 8013
Client 1 served, from 127.0.0.1
Client 2 served, from 127.0.0.1
Client 3 served, from 127.0.0.1
Server stopped
```

Terminal 2, running `daytime_client.py` (a real sample; **your date and time will differ**):

```text
Server says: Tue Dec 15 09:38:14 2026
```

1. **`time.ctime()`** gives the date and time as text in a fixed form: day, month, date, time, year. ASCII, the old code for English letters, is enough for it.
2. **`"\r\n"`** ends the line. Many internet services end a line with these two characters; `strip()` removes them in the client.
3. **`with conn:`** closes the connection after sending. The client needs this: it reads until `recv()` returns `b""`, which means "the other side has closed".
4. **The client has only two steps:** `socket()` and `connect()`. It needs no `bind()`; the operating system gives it a free port by itself.
:::

```mermaid
%% caption: Figure 7.3 — The daytime server
flowchart TD
  A[socket, bind, listen] --> B{Three clients served?}
  B -->|No| C[accept: wait for client]
  C --> D[sendall the time]
  D --> E[Close this connection]
  E --> B
  B -->|Yes| F[Close server socket]
```

### Two terminals on Windows
The server blocks its terminal while it waits, so the client needs a **second** terminal:

1. Open your folder in File Explorer. Click the address bar, type `cmd` and press Enter. Command Prompt opens in that folder.
2. Do the same again for a second window.
3. In the first, type `python daytime_server.py` (or `py daytime_server.py`). Wait for the "ready" line.
4. In the second, type `python daytime_client.py`.

In IDLE, pressing F5 for the client would stop the server, because one Shell runs one program at a time. Run at least the server in Command Prompt.

::: try
Write `hello_server.py`: it serves **one** client on port 8013, sends `Namaste from the server!` and stops. Test it with `daytime_client.py`, unchanged. Step 1: copy the lines from `import socket` to `server.listen()`. Step 2: you need `accept()` once, so no loop. Finish it. On Linux, if you see "Address already in use", wait about a minute and try again; topic 7.5 explains why.
:::

::: misconception
"The server has crashed: it prints one line and then nothing happens." It is waiting in `accept()`, and waiting is its job. Leave it running and start the client in the other terminal.
:::

::: keyidea
A server calls `socket()`, `bind()`, `listen()` and `accept()`; a client calls `socket()` and `connect()`; `accept()` returns a new socket for each client.
:::

::: check
1. What goes wrong if you write `server.bind(HOST, PORT)`?
2. The client never sends anything. How does the server know that it should send the time?
3. Suppose the server forgot to close `conn` and kept running. What would the user of the client see? Explain.
:::

## 7.3 Clients and Servers
The daytime server speaks once and hangs up. A price server must hear a question, answer it, hear the next one, and so on. How does each side know that the other has finished its sentence?

::: definition
In the **client-server model**, one program (the server) offers a service and waits, and other programs (the clients) start the conversation by connecting to it.

A **request** is a message from a client that asks for something. A **reply** (or response) is the server's answer.

A **stream** is a continuous flow of bytes with no marks between messages. TCP gives you a stream.
:::

| Criterion | Client | Server |
|---|---|---|
| Starts | when the user needs it | first, and keeps running |
| Begins the connection | yes, `connect()` | no, waits in `accept()` |
| Must know | the server's address and port | only its own port |
| Sockets | one | one for waiting, plus one per client |
| How many | many | usually one |

"Client" and "server" are **roles of programs**, not kinds of computers. In our lab, one computer runs both.

### One conversation

```mermaid
%% caption: Figure 7.4 — Socket calls in one conversation
sequenceDiagram
  participant C as Client
  participant S as Server
  S->>S: socket, bind, listen
  S->>S: accept (waits)
  C->>C: socket
  C->>S: connect
  Note over S: accept returns conn
  loop until the client leaves
    C->>S: sendall "milk tea"
    S->>C: sendall "Rs 35"
  end
  C->>S: close
  Note over S: recv returns b""
  S->>S: close conn, accept again
```

### recv() does not know about messages
One `sendall()` does **not** always match one `recv()`. Look:

```python
>>> import socket
>>> a, b = socket.socketpair()
>>> a.sendall(b"milk tea\n")
>>> b.recv(4)
b'milk'
>>> b.recv(1024)
b' tea\n'
>>> a.sendall(b"momo\n")
>>> a.sendall(b"chowmein\n")
>>> b.recv(1024)
b'momo\nchowmein\n'
>>> a.close()
>>> b.recv(1024)
b''
>>> b.close()
```

- **A part:** `recv(4)` returned only part of a message. On a real network this can happen even with `recv(1024)`, because long data travels in pieces.
- **Two together:** two messages arrived in one `recv()`. This is usual when they are sent quickly, but not certain.
- **`b""`:** the other side has closed, and no more data will come. It never means "nothing yet"; in that case `recv()` waits.

For sending there is a similar trap. `send()` may send only part of the data and returns how many bytes it took. **`sendall()`** continues until everything is sent, so always use `sendall()`.

### A protocol for the canteen
Our two programs need rules:

| Rule | Our choice |
|---|---|
| Who speaks first | the client |
| A message | one line of UTF-8 text that ends with `\n` |
| Turns | the client waits for the reply before it sends the next request |
| The end | the client closes the connection |

So "read a message" means "read until `\n`". Both programs need this, so we put it in a module (Unit 2).

::: {.example title="A module that reads one complete line"}
```python
# netline.py - read one complete line from a socket
def read_line(sock):
    """Return the next line with its newline, or "" if the other side closed."""
    data = b""
    while not data.endswith(b"\n"):
        part = sock.recv(1024)
        if part == b"":             # closed: no more data will come
            break
        data += part
    return data.decode("utf-8")
```

```python
# line_test.py - the line arrives in two parts
import socket
from netline import read_line

a, b = socket.socketpair()
a.sendall("milk ".encode("utf-8"))
a.sendall("tea\n".encode("utf-8"))
print(repr(read_line(b)))
a.sendall(b"\n")
print(repr(read_line(b)))
a.close()
print(repr(read_line(b)))
b.close()
```

```text
'milk tea\n'
'\n'
''
```

1. **Join first:** the loop adds parts to `data` until the newline arrives.
2. **Decode last:** one Nepali character is 3 bytes and may be cut between two parts. Decoding half a character gives a UnicodeDecodeError; decoding the complete line is safe.
3. **Like a file:** an empty line is `"\n"` and the end is `""`, exactly as with `f.readline()` (Python I, Unit 7).
4. **The limit:** if a client broke the "Turns" rule and sent two lines at once, `read_line()` could return both together. If the other side closes in the middle of a line, it returns the part that arrived, without `"\n"`.
:::

::: try
After `a.sendall(b"veg momo\n")`, the other side calls `b.recv(5)` twice. Then `a` is closed, and `b.recv(5)` is called once more. Step 1: the message has 9 bytes, because `\n` is one byte. Step 2: the first call gives `b'veg m'`. Give the other two results.
:::

::: misconception
"My program worked with one `recv(1024)`, so it is correct." On localhost a short message nearly always arrives whole, so the mistake stays hidden. On a real, busy network it appears as half a message. Always read until the end that your protocol defines.
:::

::: keyidea
TCP delivers a stream of bytes, not messages: your protocol must say where a message ends, and your program must read until that point.
:::

::: check
1. How does the daytime client know that the message is complete? How does the price client know?
2. What goes wrong if `read_line()` does not test for `b""`?
3. Why must the parts be joined before `decode()`?
:::

## 7.4 The Client Program
A hostel student wants to ask for one price after another, and to see a clear message, not a traceback, when the server is not running. What does a complete client look like?

::: definition
A **client program** connects to a server, sends requests, shows the replies and closes the connection.

**ConnectionRefusedError** is the exception raised by `connect()` when the computer answers but no program is listening on that port.
:::

The general plan of every client is: create a socket, connect, repeat (send a request, read the reply), close.

::: {.example title="A client for the canteen price server"}
Save this in the same folder as `netline.py`. Topic 7.5 gives the server; start the server first.

```python
# price_client.py - asks the canteen server for prices
import socket
from netline import read_line

HOST = "127.0.0.1"
PORT = 8020

try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print("Connected. Type an item, or quit.")
        while True:
            item = input("Item: ").strip()
            if item == "quit":
                break
            s.sendall((item + "\n").encode("utf-8"))
            reply = read_line(s)
            if reply == "":
                print("The server closed the connection.")
                break
            print("Server:", reply.strip())
except ConnectionRefusedError:
    print("No server on port", PORT, "- start the server first.")
except ConnectionError as e:
    print("Connection lost:", e)
```

Terminal 2, running `price_client.py` with the server running:

```text
Connected. Type an item, or quit.
Item: milk tea
Server: Rs 35
Item: pizza
Server: Not on the menu
Item: quit
```

Terminal 2, running `price_client.py` with no server:

```text
No server on port 8020 - start the server first.
```

1. **`item + "\n"`** follows the protocol. Without the newline, the server would wait for the rest of the line and the client would wait for a reply: both would wait for ever.
2. **An empty reply** means that the server has closed, so the loop must end.
3. **Leaving the `with` block** closes the socket. That tells the server we have left; the word `quit` itself is never sent.
4. **Two handlers, child first** (Unit 3): ConnectionRefusedError is a child of `ConnectionError`, and `ConnectionError` is a child of `OSError`. The second handler catches a connection that breaks in the middle. If you stop the server while a client is connected, you may see this message or that of point 2, depending on the system.
:::

```mermaid
%% caption: Figure 7.5 — The price client
flowchart TD
  A[socket, connect] -->|refused| R[Print: start the server first]
  A -->|connected| B[Ask user for item]
  B --> Q{quit?}
  Q -->|Yes| Z[Close socket]
  Q -->|No| C[sendall request, read_line]
  C -->|connection breaks| L[Print: connection lost]
  C --> D{Reply empty?}
  D -->|Yes| E[Print: server closed] --> Z
  D -->|No| F[Print reply] --> B
```

### Reading the error message
Without the `try`, a client that starts before its server stops with the first error below. The exception name is the same everywhere, but the words after it differ:

| System | Last line of the traceback |
|---|---|
| Linux | `ConnectionRefusedError: [Errno 111] Connection refused` |
| Windows | `ConnectionRefusedError: [WinError 10061] No connection could be made because the target machine actively refused it` |

So catch the **exception class**; never compare the message text. Check three things: Is the server running? Do both programs use the same port? Is `HOST` correct?

::: try
Write `price_list.py`, a client without `input()`. It asks for the prices of `["veg momo", "chowmein", "milk tea"]` in one connection and prints each item with its reply. Step 1: connect as above. Step 2: use `for item in items:` instead of `while True:`. Write the loop body.
:::

::: misconception
"The client should wait until the server starts." `connect()` does not wait for a missing server: it fails. Start the server first, then the client.
:::

::: keyidea
A client connects, then repeats "send one request, read one complete reply", and it treats a refused or broken connection as a normal event to handle.
:::

::: check
1. In `price_client.py`, what happens if the user just presses Enter? Is it safe?
2. Why would `except ConnectionError` placed before `except ConnectionRefusedError` be a mistake?
3. A client uses port 8021 and the server 8020. What does the user see?
:::

## 7.5 The Server Program
The daytime server stopped after three clients. A real server runs all day, serves anyone who comes, and does not die because one client has a problem. You must also be able to stop it. How?

::: definition
A **server program** prepares a listening socket, then repeats for ever: accept a client, serve its requests until it leaves, close that connection.

An **iterative server** serves one client at a time; other clients wait in a queue until it is free.

A **timeout** is a limit on how long a socket call may wait. After `sock.settimeout(1)`, a call on that socket that waits longer than 1 second raises **TimeoutError**.

A **socket option** is a setting of a socket, changed with `setsockopt()`.
:::

There are two loops: the **outer** loop takes clients, and the **inner** loop takes the requests of one client.

::: {.example title="The canteen price server"}
```python
# price_server.py - tells canteen prices, one client after another
import os
import socket
from netline import read_line

HOST = "127.0.0.1"
PORT = 8020
MENU = {"veg momo": 150, "chowmein": 120, "milk tea": 35}

def make_reply(item):
    if item in MENU:
        return f"Rs {MENU[item]}"
    return "Not on the menu"

def serve_client(conn):
    """Answer requests until the client leaves; return how many."""
    count = 0
    while True:
        line = read_line(conn)
        if line == "":                          # the client has closed
            return count
        reply = make_reply(line.strip().lower())
        conn.sendall((reply + "\n").encode("utf-8"))
        count += 1

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        if os.name == "posix":                  # Linux and macOS, not Windows
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen()
        server.settimeout(1)                    # so that Ctrl+C works on Windows
        print("Price server ready on port", PORT, "- Ctrl+C stops it")
        while True:
            try:
                conn, address = server.accept()
            except TimeoutError:
                continue                        # nobody came: wait again
            with conn:
                try:
                    print("Client served, requests:", serve_client(conn))
                except (OSError, UnicodeDecodeError) as e:
                    print("Client lost:", e)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Server stopped")
```

Two clients ran one after the other: the one shown in 7.4, then this one. Finally, Ctrl+C was pressed in Terminal 1.

Terminal 2, running `price_client.py` again:

```text
Connected. Type an item, or quit.
Item: Veg Momo
Server: Rs 150
Item: quit
```

Terminal 1, running `price_server.py` (your terminal may also show `^C`):

```text
Price server ready on port 8020 - Ctrl+C stops it
Client served, requests: 2
Client served, requests: 1
Server stopped
```

1. **`make_reply()`** knows prices but nothing about sockets, so you can test it alone. To build another service, change only this function.
2. **`serve_client()`** is the inner loop. `strip()` removes the newline, and `lower()` makes `Veg Momo` match the menu.
3. **The outer loop** goes back to `accept()`, so the next client gets service. `OSError` covers a broken connection and a TimeoutError, so a lost client is reported and the server continues.
4. **The `if __name__` line** (Unit 2) lets another file import `make_reply()` without starting the server.
:::

```mermaid
%% caption: Figure 7.6 — The price server: an outer loop for clients, an inner loop for requests
flowchart TD
  A[socket, options, bind, listen] --> B[accept: wait up to 1 second]
  B --> T{Client came?}
  T -->|No, TimeoutError| B
  T -->|Yes| C[read_line]
  C --> D{Client has closed?}
  D -->|No| E[make_reply, sendall] --> C
  D -->|Yes| F[Print number of requests]
  F --> G[Close conn] --> B
  C -->|client lost| H[Print the problem] --> G
```

Ctrl+C leaves both loops from any step.

::: {.interactive file="client-server.html"}
The user types `Milk Tea`, and the network delivers at most 4 bytes for one `recv()`. Predict how many `recv()` calls the server needs before it can answer. Check it on the page. Then untick "The client sends `\n` after each item" and predict which program is waiting at the end.
:::

### Stopping a waiting server
On Linux, Ctrl+C interrupts `accept()` at once. On **Windows**, Ctrl+C is usually not noticed while a socket call is blocked; Python sees it only when the call ends. That is why we set a timeout: `accept()` ends every second, and then the KeyboardInterrupt arrives.

The timeout belongs to the waiting socket only, not to `conn`. If a client is connected but silent (perhaps its computer lost power), `recv()` keeps waiting, and so do Ctrl+C on Windows and all other clients. Close the client first, press **Ctrl+Break**, or close the server's window.

### "Address already in use"
`bind()` fails when the port is not free:

| System | Last line of the traceback |
|---|---|
| Linux | `OSError: [Errno 98] Address already in use` |
| Windows | `OSError: [WinError 10048] Only one usage of each socket address (protocol/network address/port) is normally permitted` |

There are two causes:

1. **Another server is still running**, often in a forgotten window. Stop it, or choose another port. This is the usual cause on Windows.
2. **You restarted very quickly on Linux or macOS.** The system keeps a closed connection's port reserved for a short time, about a minute on Linux. The option **SO_REUSEADDR** tells it to allow the restart. (`daytime_server.py` has no such option, so there you wait.)

**Do not set SO_REUSEADDR on Windows.** There it means something else: if both servers set it, the second may take a port that is already in use, and you cannot know which one a client will reach. Windows does not need it for a restart, so the code tests `os.name`, which is `"posix"` on Linux and macOS and `"nt"` on Windows.

### The Windows firewall
A **firewall** is a program that allows or blocks network connections. If a server uses `HOST = "0.0.0.0"` (or `""`), it accepts clients from other computers, and Windows may ask whether to allow Python on the network. With `127.0.0.1` the question usually does not appear. If it does, choose Cancel; localhost usually still works. Use `0.0.0.0` only if your teacher asks: our protocol has no password.

### Two clients at the same moment
Start two clients together. The second one prints `Connected`, because the operating system puts it in the queue, but its first request gets no reply until the first client leaves. For short visits this is acceptable. Unit 8 introduces **threads**, which let one server look after several clients at the same time.

::: try
Add a request `menu` to the server: the reply is the names of all items on one line, `veg momo, chowmein, milk tea`. Step 1: only `make_reply()` changes. Step 2: `", ".join(...)` (Unit 1) makes the line. Why must the reply be on one line?
:::

::: misconception
"After `accept()`, the server socket is busy with this client." The waiting socket never carries data. Each client gets its own `conn`. Closing `conn` ends one conversation; closing the server socket ends the service.
:::

::: keyidea
A general server has an outer loop that accepts clients and an inner loop that answers one client's requests until `recv()` returns `b""`.
:::

::: check
1. Which lines would you change to make a server that gives exam room numbers instead of prices?
2. On Windows, a user closes the client's window in the middle of a conversation, and `recv()` raises ConnectionResetError. What does the price server do?
3. Sita starts `price_server.py` on Windows and gets WinError 10048. What has probably happened, and what should she do?
:::

## Connections
A socket is used much like a file (Unit 3): you open it, read, write and close it with `with`, and network errors are children of `OSError`. The server's menu was a dictionary; with a database (Unit 6) the prices would remain after the server stops. A GUI client (Unit 5) would need care, because a blocked `recv()` freezes the window.

Unit 8 takes the next two steps: threads, so that clients need not queue, and Django, which builds websites. A web browser is also a client. It follows a protocol called HTTP, with requests and replies like ours, but more rules.

## Summary
- An IP address identifies a computer, a port identifies a program on it, and `127.0.0.1` (localhost) is your own computer.
- TCP makes a connection and delivers all bytes in order; UDP sends separate messages without a guarantee.
- Sockets carry bytes: `encode()` before `sendall()`, `decode()` after the whole message has arrived.
- Server order: `socket()`, `bind()`, `listen()`, `accept()`. Client order: `socket()`, `connect()`.
- `recv(n)` returns at most `n` bytes, perhaps only part of a message; it returns `b""` when the other side has closed.
- A protocol must say where a message ends; ours ends with `\n`.
- Start the server first, or the client gets a ConnectionRefusedError.
- Use a port above 1023, and set SO_REUSEADDR on Linux and macOS but not on Windows.
- An iterative server serves one client at a time; the others wait.

## Key terms
| Term | Meaning |
|---|---|
| Network | a group of computers that can exchange data |
| IP address | the number that identifies a computer on a network |
| Port | a number (0 to 65535) that identifies a program on a computer |
| localhost | the name of your own computer, address `127.0.0.1` |
| Protocol | the rules both sides follow when they communicate |
| Socket | an object that is one end of a communication between two programs |
| TCP | a protocol with a connection; all bytes arrive, in order |
| UDP | a protocol without a connection; messages may be lost |
| Encode / decode | turn `str` into `bytes` / `bytes` into `str` |
| Client / server | the program that connects and asks / the program that waits and answers |
| Request / reply | a message that asks / the answer to it |
| Daytime service | a service on port 13 that sends the date and time and closes |
| Block | wait inside a call until something happens |
| Stream | a continuous flow of bytes without message marks |
| ConnectionRefusedError | no program is listening on that port |
| Iterative server | a server that serves one client at a time |
| Timeout | a limit on how long a call may wait |
| Socket option | a setting of a socket, such as SO_REUSEADDR |
| Firewall | a program that allows or blocks network connections |

## Practice questions

### Short answer
**Q1.** Define socket and port. *[2 marks · Remember]*

**Q2.** Differentiate between TCP and UDP, with one use of each. *[2 marks · Understand]*

**Q3.** `conn.sendall("Rs 35")` fails. Name the error and write the correct statement. *[2 marks · Apply]*

**Q4.** What does it mean when `recv()` returns `b""`? What happens if a `while True` loop ignores it? *[2 marks · Understand]*

**Q5.** Why does our daytime server use port 8013 and not port 13? *[2 marks · Understand]*

**Q6.** A client stops with ConnectionRefusedError. Give two possible causes and the cure for each. *[2 marks · Analyse]*

**Q7.** Write the statements that create a TCP server socket on `127.0.0.1`, port 9000, and wait for one client. *[2 marks · Apply]*

### Medium answer
**Q8.** Explain the client-server model. Compare a client and a server under four criteria. *[5 marks · Understand]*

**Q9.** Write a daytime client that appends the line it receives to the file `times.txt` and prints `Saved`. If the server is not running, it prints a clear message and changes no file. *[5 marks · Apply]* *(links Unit 3)*

**Q10.** "One `sendall()` gives one `recv()`." Explain why this is wrong for TCP. Write a function that reads one complete line from a socket. *[5 marks · Apply]*

**Q11.** A student restarts a server and sees an "address in use" error. Analyse the possible causes on Linux and on Windows, and explain how SO_REUSEADDR should be used on each. *[5 marks · Analyse]*

### Long answer
**Q12.** Explain TCP socket programming in Python: the order of calls in a server and a client, with a diagram, and the use of bytes. Write an echo server, which sends back whatever it receives until the client leaves, and a client to test it. *[10 marks · Apply]*

**Q13.** Design a library server. A client may send `FIND title` to learn how many copies are free, or `BORROW title` to take one. Keep the books in a class. State your protocol, write the class and the server, and show a sample run. *[10 marks · Create]* *(links Unit 2)*

### Application
**Q14.** A classmate wrote this server so that customers can ask for the price of thukpa. It does not work. *[10 marks · Evaluate]*

```python
# thukpa_buggy.py - a price server with several mistakes
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind("127.0.0.1", 8020)
conn = server.accept()
while True:
    item = conn.recv(1024)
    if item == "thukpa":
        conn.send("Rs 200")
```

(a) Find the mistakes and explain the effect of each. (b) Write a corrected server that serves clients one after another. (c) At lunch time, 20 hostel computers connect together, and some users leave their client open while they think. Judge whether this one-at-a-time design is good enough, and recommend an improvement.

## Answers

### Before you start
1. `"\n"` for an empty line, and `""` (an empty string) at the end of the file.
2. `except FileNotFoundError` first. It is a child of `OSError`, so if `OSError` came first it would catch everything and the special handler would never run.
3. It closes the file, then the error continues to the caller.

### 7.1 Introduction
1. The IP address finds the computer. Many programs may use the network on that computer, so the port is needed to find the right one.
2. TCP. Every mark must arrive, complete and in order. TCP sends lost data again; UDP does not.
3. `127.0.0.1` always means "this same computer", so her client looks for a server on her own laptop. She will normally get a ConnectionRefusedError.

**Your turn:** characters: 4 + 4 = 8. Bytes: 4 × 1 + 4 × 3 = 16.

```python
>>> text = "Tea चिया"
>>> len(text), len(text.encode("utf-8"))
(8, 16)
```

### 7.2 A Daytime Server
1. A TypeError, because `bind()` takes one argument, a tuple. Write `server.bind((HOST, PORT))`.
2. The connection itself is the request. When `accept()` returns, a client has connected, and the daytime protocol says: send the time now.
3. Nothing: the client would wait for ever. It reads until `recv()` returns `b""`, and that happens only when the server closes the connection. The time has arrived, but the `print()` comes after the loop.

**Your turn:**

```python
# hello_server.py - greets one client and stops
import socket

HOST = "127.0.0.1"
PORT = 8013

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.bind((HOST, PORT))
    server.listen()
    print("Hello server ready")
    conn, address = server.accept()
    with conn:
        conn.sendall("Namaste from the server!\r\n".encode("ascii"))
print("Server stopped")
```

Terminal 1, running `hello_server.py`:

```text
Hello server ready
Server stopped
```

Terminal 2, running `daytime_client.py`:

```text
Server says: Namaste from the server!
```

The client works unchanged because both servers follow the same protocol: send one line, then close.

### 7.3 Clients and Servers
1. The daytime client reads until the server closes (`b""`). The price client reads until the newline `\n`, because the connection stays open for the next request.
2. After the other side closes, `recv()` returns `b""` again and again. `data` never ends with `\n`, so the loop runs for ever.
3. A part may end in the middle of a character that uses several bytes, such as a Nepali letter. Decoding that part gives a UnicodeDecodeError. The complete line always contains whole characters.

**Your turn:** the second call gives `b'omo\n'` (the 4 bytes that are left). After `a` is closed, the third gives `b''`.

### 7.4 The Client Program
1. The client sends `"\n"`, an empty line. The server reads `"\n"`, which is not `""`, so it does not think that the client has left. It replies `Not on the menu`. It is safe.
2. ConnectionRefusedError is a child of ConnectionError, so the first handler would catch it. The user would see "Connection lost" instead of the helpful "start the server first".
3. `No server on port 8021 - start the server first.` Nothing listens on port 8021. The message suggests one cause; a wrong port is another.

**Your turn:**

```python
# price_list.py - asks for several prices in one connection
import socket
from netline import read_line

HOST = "127.0.0.1"
PORT = 8020
items = ["veg momo", "chowmein", "milk tea"]

try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        for item in items:
            s.sendall((item + "\n").encode("utf-8"))
            print(f"{item:<10}{read_line(s).strip():>8}")
except ConnectionRefusedError:
    print("No server on port", PORT)
```

Terminal 2, running `price_list.py` with `price_server.py` in Terminal 1:

```text
veg momo    Rs 150
chowmein    Rs 120
milk tea     Rs 35
```

### 7.5 The Server Program
1. The data (`MENU`) and `make_reply()`, and the "ready" message. The socket code and the protocol stay the same.
2. ConnectionResetError is a child of ConnectionError, and so of OSError. The `except` clause prints `Client lost:` and the reason, `with conn:` closes that connection, and the outer loop accepts the next client. (On Linux, the system usually closes the socket of a stopped program normally, so `recv()` returns `b""` and the server prints `Client served`.) A client whose computer loses power is a different case: usually no message arrives at all, so `recv()` keeps waiting, and the other clients wait too. A timeout on `conn`, `conn.settimeout(60)`, would cure this: `recv()` then raises TimeoutError, a child of OSError, and the same `except` clause handles it.
3. The port is in use. Most likely an earlier copy of the server is still running in another window. She should stop it with Ctrl+C there, or close that window. If another program uses the port, she should change `PORT` in both the server and the client.

**Your turn:**

```python
# menu_reply.py - make_reply() with a "menu" request
MENU = {"veg momo": 150, "chowmein": 120, "milk tea": 35}

def make_reply(item):
    if item == "menu":
        return ", ".join(MENU)
    if item in MENU:
        return f"Rs {MENU[item]}"
    return "Not on the menu"

print(make_reply("menu"))
print(make_reply("chowmein"))
```

```text
veg momo, chowmein, milk tea
Rs 120
```

Joining a dictionary joins its keys. The reply must be one line because the protocol says that a message ends at `\n`: the client would read only the first line, and the rest would be mixed with the next reply.

### Practice questions
**Q1.** A socket is an object that is one end of a communication between two programs; a program sends and receives data through it. A port is a number from 0 to 65535 that identifies one program or service on a computer, such as 13 for the daytime service.

**Q2.** TCP makes a connection first, sends lost data again and keeps the bytes in order; it is used for web pages, files and payments. UDP sends separate messages without a connection, and they may be lost or arrive out of order; it is used for live voice and online games.

**Q3.** `TypeError: a bytes-like object is required, not 'str'`. Correct: `conn.sendall("Rs 35\n".encode("utf-8"))` (the `\n` is needed if messages end with a newline).

**Q4.** The other side has closed the connection and no more data will come. A loop that ignores it runs for ever, because every later `recv()` returns `b""` at once.

**Q5.** Ports 0 to 1023 are reserved for standard services. On Linux an ordinary user gets a PermissionError for them, and on any system they may be needed by a real service. A port above 1023 avoids both problems.

**Q6.** (1) The server is not running: start it before the client. (2) The client uses a different port from the server (or a wrong address): make `HOST` and `PORT` agree in both programs.

**Q7.**

```python
import socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 9000))
server.listen()
conn, address = server.accept()
```

**Q8.** Marking points: model explained with request and reply (2 marks); four correct criteria (2 marks; ½ each); an example (1 mark).

Model answer: In the client-server model, the work is shared between two kinds of programs. A server offers a service. It starts first, opens a port and waits. A client starts when a user needs the service. It connects to the server's IP address and port, sends a request, and receives a reply. Many clients can use one server, so the data is kept in one place. For example, a canteen server keeps the menu. Every hostel computer runs a client, which sends `milk tea` and receives `Rs 35`. If the price changes, only the server is changed.

| Criterion | Client | Server |
|---|---|---|
| Starts the connection | yes, with `connect()` | no, waits in `accept()` |
| Running time | only when needed | all the time |
| Must know | the server's address and port | only its own port |
| Sockets | one | one for waiting and one for each client |

The order of calls also differs. A server calls `socket()`, `bind()`, `listen()` and `accept()`; a client calls only `socket()` and `connect()`. Both must follow the same protocol, which says how a message looks, where it ends and who speaks first. Client and server are roles of programs, not kinds of computers: in the laboratory both can run on one computer, using the address `127.0.0.1`. Other examples are a web browser (client) with a website (server), and a payment app with the company's server.

**Q9.** Marking points: correct socket and connection (1 mark); reads until `b""` and decodes (1 mark); appends with mode `"a"` and an encoding (1 mark); handles ConnectionRefusedError (1 mark); file opened only after the data has arrived, and output (1 mark).

```python
# save_time.py - save the time from a daytime server
import socket

HOST = "127.0.0.1"
PORT = 8013

try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        data = b""
        while True:
            part = s.recv(1024)
            if part == b"":
                break
            data += part
    with open("times.txt", "a", encoding="utf-8") as f:
        f.write(data.decode("ascii").strip() + "\n")
    print("Saved")
except ConnectionRefusedError:
    print("The daytime server is not running.")
```

Terminal 2, running `save_time.py` with `daytime_server.py` in Terminal 1:

```text
Saved
```

Terminal 2, running `save_time.py` with no server:

```text
The daytime server is not running.
```

The client joins the parts until the server closes. Mode `"a"` keeps the old lines and adds a new one. The file is opened only after the whole line has arrived. If `connect()` fails, Python jumps straight to the handler, so the file is not created or changed. `strip()` removes the `\r\n` of the network, and `"\n"` ends the line in the file.

**Q10.** Marking points: TCP is a stream without message marks (1 mark); a part may arrive, or two messages together (1 mark); `b""` at the end (1 mark); correct function with a loop, joining and decoding last (2 marks).

Model answer: TCP delivers a stream: all bytes arrive, and in the right order, but nothing marks where one `sendall()` ended and the next began. Long data travels over the network in pieces. `recv(1024)` waits until some data is there and then returns what has arrived, at most 1024 bytes. So one message may need several `recv()` calls: after `sendall(b"milk tea\n")`, `recv(4)` gives only `b"milk"`. In the same way, two short messages sent quickly may arrive together in one `recv()`. On localhost short messages usually arrive whole, so the mistake often stays hidden until the program is used on a real network.

The protocol must therefore say where a message ends, for example with a newline, and the receiver must read until then:

```python
def read_line(sock):
    data = b""
    while not data.endswith(b"\n"):
        part = sock.recv(1024)
        if part == b"":
            break
        data += part
    return data.decode("utf-8")
```

The loop joins the parts until the newline arrives. If `recv()` returns `b""`, the other side has closed, so the loop must stop; without this test it would run for ever. The bytes are decoded only at the end, because one Nepali character uses 3 bytes and could be cut between two parts. The function suits a protocol in which each side waits for the reply before it sends again. For sending, `sendall()` is used and not `send()`, because `send()` may send only a part.

**Q11.** Marking points: error comes from `bind()`, port not free (1 mark); cause 1, another server still running (1 mark); cause 2, quick restart on Linux/macOS (1 mark); SO_REUSEADDR on Linux (1 mark); why not on Windows, with `os.name` test (1 mark).

Model answer: The error comes from `bind()`: the server asks for a port that is not free. Linux shows `[Errno 98] Address already in use`; Windows shows `[WinError 10048] Only one usage of each socket address ... is normally permitted`. Both are an `OSError`.

The first possible cause is the same on every system: another program, often an older copy of the same server in a forgotten window, is still listening on the port. The cure is to stop it with Ctrl+C or close its window, or to use another port in both the server and the client. SO_REUSEADDR is not the cure for this.

The second cause is found on Linux and macOS. After a server closes a connection, the system keeps the port reserved for a short time, about a minute on Linux. A server that is restarted in this time cannot bind, although no program is running. The student can wait, or set the option before `bind()`:

```python
if os.name == "posix":
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
```

On Windows the option should not be set. Windows does not need it for a restart, and there it has a different meaning: if both servers set it, the second may take a port that is already in use, and it is not certain which server a client will reach. That would hide the real mistake. The test `os.name == "posix"` is true on Linux and macOS and false on Windows, where `os.name` is `"nt"`, so the same program is right on both. On Windows, the student should look for the old server window first.

**Q12.** Marking points:

- Meaning of socket, IP address, port and TCP (2 marks).
- Server calls `socket`, `bind`, `listen`, `accept` and client calls `socket`, `connect`, each explained (2 marks).
- Diagram of the conversation (1 mark).
- Bytes: `encode()`, `decode()`, `sendall()`, `recv()` and `b""` (1 mark).
- Echo server (2 marks); client and correct sample output (2 marks).

Model answer: A socket is one end of a communication between two programs. A server is found by its IP address, which identifies the computer, and its port, which identifies the program. TCP is a protocol that first makes a connection and then delivers all bytes in order. Python's `socket` module gives us TCP sockets with `socket.socket(socket.AF_INET, socket.SOCK_STREAM)`.

The server works in this order. `socket()` creates the socket. `bind((HOST, PORT))` gives it an address and a port; the argument is one tuple. `listen()` makes it ready for clients. `accept()` waits for a client and returns a new socket, `conn`, for talking to this client, and the client's address. The server then receives and sends through `conn` and closes it. The client needs only `socket()` and `connect((HOST, PORT))`. The server must be started first; otherwise `connect()` raises ConnectionRefusedError. The whole conversation is:

```text
Server                          Client
socket, bind, listen
accept (waits)   <------------  socket, connect
recv             <------------  sendall
sendall          ------------>  recv
recv gives b""   <------------  close
close conn
```

Sockets carry bytes. Text is turned into bytes with `encode("utf-8")` before sending, and back with `decode("utf-8")` after receiving. `sendall()` sends everything. `recv(1024)` returns at most 1024 bytes, perhaps only a part of a message, and returns `b""` when the other side has closed.

```python
# echo_server.py - sends back whatever one client sends
import socket

HOST = "127.0.0.1"
PORT = 8030

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.bind((HOST, PORT))
    server.listen()
    print("Echo server ready")
    conn, address = server.accept()
    with conn:
        while True:
            data = conn.recv(1024)
            if data == b"":
                break
            conn.sendall(data)
print("Client left, server stopped")
```

```python
# echo_client.py - sends two lines and prints the echoes
import socket
from netline import read_line

HOST = "127.0.0.1"
PORT = 8030

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    for text in ["Namaste", "नमस्ते"]:
        s.sendall((text + "\n").encode("utf-8"))
        print("Echo:", read_line(s).strip())
```

Terminal 1, running `echo_server.py`:

```text
Echo server ready
Client left, server stopped
```

Terminal 2, running `echo_client.py`:

```text
Echo: Namaste
Echo: नमस्ते
```

The server does not decode, because it returns the same bytes; so a message cut into parts is no problem for it. The client needs complete lines, so it uses `read_line()` from `netline.py` (topic 7.3), which reads until the newline. When the client leaves its `with` block, the socket closes, the server's `recv()` returns `b""`, and the server ends.

**Q13.** Marking points:

- Protocol: message format, end of message, turns, replies and errors (2 marks).
- Class with the books as data and methods for find and borrow (3 marks).
- Server: calls in the right order, loop over clients and requests, `b""` handled (3 marks).
- Sample run that shows the number going down and a wrong request (2 marks).

Model answer: *Protocol.* Each message is one line of UTF-8 text that ends with `\n`. The client speaks first and waits for the reply before it sends again. A request is a command, a space and a title: `FIND title` or `BORROW title`. The reply is one line. For a wrong command or an unknown title the server also sends a reply, so the client never waits for ever. The client closes the connection to finish.

*Design.* The class `Library` holds the books and knows nothing about sockets, so it can be tested alone. One object is made when the server starts, and all clients share it. If one client borrows a book, the next client sees the smaller number. `split()` cuts the request into words: the first is the command, and `join()` puts the others together again, so a title may contain spaces.

```python
# library_server.py - find and borrow books over the network
import os
import socket
from netline import read_line

class Library:
    def __init__(self, books):
        self.books = books                      # title -> free copies

    def find(self, title):
        return f"{self.books[title]} free"

    def borrow(self, title):
        if self.books[title] == 0:
            return "Sorry, no copy is free"
        self.books[title] -= 1
        return f"Borrowed, {self.books[title]} left"

    def reply(self, request):
        words = request.lower().split()
        command = words[0] if words else ""     # an empty line has no words
        title = " ".join(words[1:])
        if command not in ("find", "borrow"):
            return "Use FIND title or BORROW title"
        if title not in self.books:
            return "No such book"
        if command == "find":
            return self.find(title)
        return self.borrow(title)

def main():
    library = Library({"learning python": 1, "muna madan": 3})
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        if os.name == "posix":
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind(("127.0.0.1", 8020))
        server.listen()
        server.settimeout(1)
        print("Library server ready")
        while True:
            try:
                conn, address = server.accept()
            except TimeoutError:
                continue
            with conn:
                try:
                    while True:
                        line = read_line(conn)
                        if line == "":
                            break
                        answer = library.reply(line) + "\n"
                        conn.sendall(answer.encode("utf-8"))
                    print("Client left")
                except (OSError, UnicodeDecodeError) as e:
                    print("Client lost:", e)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Server stopped")
```

The client of topic 7.4 works unchanged, because the line protocol and the port are the same.

Terminal 2, running `price_client.py` with `library_server.py` in Terminal 1:

```text
Connected. Type an item, or quit.
Item: FIND Learning Python
Server: 1 free
Item: BORROW Learning Python
Server: Borrowed, 0 left
Item: BORROW Learning Python
Server: Sorry, no copy is free
Item: RETURN Muna Madan
Server: Use FIND title or BORROW title
Item: quit
```

The numbers are kept in memory, so they are lost when the server stops. A file or a database would keep them.

**Q14.** Marking points:

- (a) At least five mistakes with their effects (5 marks; 1 each).
- (b) Corrected server: tuple in `bind()`, `listen()`, two names for `accept()`, encode and decode, `b""` test, loop over clients (3 marks).
- (c) A judgement with a reason, and an improvement; a good answer also notes that other computers cannot reach `127.0.0.1` (2 marks).

Model answer: (a) In the order in which the program meets them:

1. `bind("127.0.0.1", 8020)` has two arguments, but `bind()` takes one tuple: a TypeError.
2. `listen()` is missing, so `accept()` fails with an OSError.
3. `accept()` returns two things. Here `conn` is a tuple, so `conn.recv` gives an AttributeError.
4. `recv()` returns bytes, and `item == "thukpa"` compares bytes with a string. This is always False, so the client never gets a reply and waits for ever. If the client sends a newline, that must also be removed.
5. `conn.send("Rs 200")` sends a `str`: a TypeError. `sendall()` should be used, with encoded text.
6. When the client leaves, `recv()` returns `b""` again and again, and the loop runs for ever.
7. An unknown item gets no reply, one `recv()` may give only part of a request, only one client is ever accepted, and no socket is closed.

(b)

```python
# thukpa_fixed.py - the corrected price server
import os
import socket
from netline import read_line

HOST = "127.0.0.1"          # for testing; "0.0.0.0" to serve the hostel
PORT = 8020
PRICES = {"thukpa": 200}

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    if os.name == "posix":
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    print("Thukpa server ready")
    while True:
        conn, address = server.accept()
        with conn:
            try:
                while True:
                    line = read_line(conn)
                    if line == "":
                        break
                    item = line.strip().lower()
                    if item in PRICES:
                        reply = f"Rs {PRICES[item]}\n"
                    else:
                        reply = "Not on the menu\n"
                    conn.sendall(reply.encode("utf-8"))
            except (OSError, UnicodeDecodeError) as e:
                print("Client lost:", e)
```

Terminal 2, running `price_client.py` with `thukpa_fixed.py` in Terminal 1:

```text
Connected. Type an item, or quit.
Item: thukpa
Server: Rs 200
Item: momo
Server: Not on the menu
Item: quit
```

This version has no timeout, so on Windows Ctrl+C may work only after the next client connects; `price_server.py` shows the cure.

The address: `127.0.0.1` can be reached only from the same computer, so it is right for testing in class. For the hostel's computers, the server must use `HOST = "0.0.0.0"`, which accepts clients from other computers, and `HOST` in each client must be the server computer's own IP address, for example `192.168.1.5`. The firewall must also allow it. Do this only with permission.

(c) It is not good enough for lunch time. The server is iterative: it stays with one client until that client leaves. If one user keeps the client open while thinking, the other 19 are connected but get no reply. The design is fine when each visit is very short, for example when a client connects, asks one question and closes at once. So a small improvement is to change the client: connect only after the user has typed the item, and close after the reply. The better improvement is a server that uses threads (Unit 8), so that it can look after several clients at the same time and a slow user delays nobody else. I would recommend threads, because the server then does not depend on every client behaving well.

## Further reading
- Mark Lutz, *Learning Python* (5th Edition, O'Reilly): the parts on Unicode and byte strings (`encode()`, `decode()`), on modules, and on exceptions and the `with` statement. It does not teach sockets.
- Mark Lutz, *Python Pocket Reference* (O'Reilly): a quick reference for `bytes`, string encoding and the exception classes.
- The official documentation at docs.python.org: Library Reference, "socket — Low-level networking interface" (with an echo example), and the "Socket Programming HOWTO".
- RFC 867, "Daytime Protocol": the original two-page description of the daytime service.
