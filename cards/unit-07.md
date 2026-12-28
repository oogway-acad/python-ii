# Unit 7: Network Programming — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 7.1a Addresses, ports, TCP and UDP | 35 min | Easy | "an IP address is enough to reach a program" | Choose TCP or UDP, with a reason |
| 7.1b Text becomes bytes | 25 min | Medium | one character = one byte; `str` equals `bytes` | Count characters and bytes of mixed text |
| 7.2 A daytime server | 50 min | Medium | a silent server looks crashed | `hello_server.py` with the client unchanged |
| 7.3 Clients, servers and complete messages | 45 min | Hard | "one `sendall()` gives one `recv()`" | Explain the stream; write `read_line()` |
| 7.4 The client program | 25 min | Medium | expecting `connect()` to wait for the server | `price_list.py`, several prices in one connection |
| 7.5 The server program | 60 min | Hard | two sockets; two loops; "address in use" | Word server with a protocol table |

**Needs from before:** Unit 2 (modules, `if __name__ == "__main__":`), Unit 3 (`try`/`except`, `with`, `OSError`, `bytes`), Python I `f.readline()`, running scripts in Command Prompt. **Sets up:** Unit 8 (threads, so clients need not queue; Django and HTTP).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.1a Addresses, ports, TCP and UDP

*35 min · Session 1 · Easy*

::: keyidea
An IP address finds the **computer**, a port finds the **program**, a protocol gives the rules, and a socket is the end a program sends and receives through.
:::

**Open with.** One canteen, many hostel computers. The canteen keeps its prices on one computer and every hostel computer asks for them. If a price changes, it changes in one place. eSewa and Facebook work the same way.

**Board example.** Hostel building = IP address, room number = port, door = socket. Draw Figure 7.2: two clients reach `127.0.0.1`; port 8013 goes to the daytime server, 8020 to the price server. Then write `127.0.0.1` = localhost = "this same computer"; data never leaves the machine.

**Ask the class.**

1. "Why does a client need both an IP address and a port?" → **the address finds the computer; many programs use the network there, so the port finds the right one**. Silence means they think the address is enough.
2. "Exam marks to the university: TCP or UDP?" → **TCP**: every mark must arrive, complete, in order. UDP means they have not linked "lost data is not sent again".
3. "Your friend types `127.0.0.1` on her laptop to reach your server. What happens?" → **her client looks on her own laptop; normally a ConnectionRefusedError**. "It works" means localhost is not yet understood.

::: misconception
"An IP address is enough to reach a program." Ask: one computer runs a web server, a database and the price server together. Which one gets the message? Only the port decides.
:::

**Check before moving on.** "What does an IP address find, and what does a port find?" (the computer; the program)

**Assign.**

- **Easy:** Practice Q1, Q2.
- **Core:** For a payment, a live call, a file download and exam marks, choose TCP or UDP and give one reason each. *Rubric: right protocol (1 each), reason using order or lost data (1 each).*
- **Stretch:** Explain to a friend, in 60 words, why a classroom server on `127.0.0.1` cannot be reached from another laptop.

**Use.** Notes 7.1, Figure 7.2, TCP/UDP table · Exam: Q1, Q2.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.1b Text becomes bytes

*25 min · Session 1 · Medium*

::: keyidea
A network carries **bytes, not characters**. `encode("utf-8")` before sending, `decode("utf-8")` after receiving. Both sides must use the same encoding: that is part of the protocol.
:::

**Open with.** In Unit 3, `open()` converted text for you. A socket does not. Run `len("मोमो"), len("मोमो".encode("utf-8"))` and let students guess first: `(4, 12)`.

**Board example.** Run the `socketpair()` example live. `a.sendall("Namaste")` → let the TypeError happen: *a bytes-like object is required, not 'str'*. Then `a.sendall("Namaste".encode("utf-8"))`, `b.recv(1024)` → `b'Namaste'`, `.decode("utf-8")` → `'Namaste'`, then `close()` both. Point out `b"Rs 150" == "Rs 150"` is `False`.

**Ask the class.**

1. ConcepTest 1: `print(b"tea" == "tea", len("मो"), len("मो".encode("utf-8")))` → **B, `False 2 6`**. A or D: bytes and text look alike so "equal". C or D: one character is always one byte; each Nepali character here takes 3.
2. "What does `recv(1024)` return?" → **at most 1024 bytes, after waiting for data**. "1024 characters" mixes bytes and text.
3. "Who decides the encoding, the client or the server?" → **both must use the same one; it is part of the protocol**. "Either side" means they think `decode()` can guess.

::: misconception
"One character is one byte." True for English letters in UTF-8, false for Nepali (3 bytes each). Have pairs count `"Tea चिया"` on paper before checking with `len()`.
:::

**In-class activity (5 min, vote and re-vote).** Run ConcepTest 1: vote, pair discussion, re-vote.

**Check before moving on.** "`s.sendall("Namaste")` fails. Correct it." (`s.sendall("Namaste".encode("utf-8"))`)

**Assign.**

- **Easy:** Practice Q3.
- **Core:** The "Your turn": characters and UTF-8 bytes of `"Tea चिया"`, worked in two steps, then checked with `len()`. *Rubric: characters 8 (1), bytes 16 (2), working shown (1).*
- **Stretch:** Write the shell lines that send `"नमस्ते"` through a `socketpair()` and print the text that arrives.

**Use.** Notes 7.1 "Text must become bytes", socketpair example · Exam: Q3.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.2 A daytime server

*50 min · Session 2 (lab) · Medium*

::: keyidea
A server calls `socket()`, `bind()`, `listen()`, `accept()`; a client calls `socket()` and `connect()`. `accept()` blocks, then returns a **new socket** for this client and its address.
:::

**Open with.** Play the four steps as a phone call. A student is the server: *buy a telephone* (`socket`), *get a number* (`bind`, write 8013), *switch it on* (`listen`), *wait* (`accept`). Another student calls. The server passes the call to a friend who talks (`conn`), then waits for the next call. The friend is the new socket.

**Board example.** Two Command Prompt windows, server on the left (`title SERVER`). Run `daytime_server.py`, then `daytime_client.py` three times; wait until every pair sees `Client 1 served`. Then explain with Figure 7.3: `bind((HOST, PORT))` takes **one tuple**; `with conn:` closes the connection, so the client's `recv()` gets `b""` and stops. Port 8013, not 13: ports 0 to 1023 are reserved, and Linux gives a PermissionError.

**Ask the class.**

1. ConcepTest 2: "Client started first, server one minute later. What does the client do?" → **B, stops with a ConnectionRefusedError**. A: thinks `connect()` waits like `accept()`. D: thinks client and server are one program. Then everyone tests it.
2. "What goes wrong with `server.bind(HOST, PORT)`?" → **TypeError; `bind()` takes one tuple**.
3. "The client never sends anything. How does the server know to send the time?" → **the connection itself is the request**.

::: misconception
"The server has crashed: one line, then nothing." It is waiting in `accept()`. Ask "who is waiting for whom?" and have students point to the waiting line.
:::

**Check before moving on.** "Put in order: `accept`, `bind`, `socket`, `listen`. What two things does `accept()` return?" (socket, bind, listen, accept; a new socket for this client, and the client's address)

**Assign.**

- **Easy:** Practice Q5, Q7.
- **Core:** The "Your turn" `hello_server.py`: serve one client, send `Namaste from the server!`, stop; test with `daytime_client.py` unchanged. *Rubric: four steps in order (2), tuple in `bind()` (1), encoded text sent and `conn` closed (1), client output shown (1).*
- **Stretch:** Practice Q9: a daytime client that appends the time to `times.txt`.

**Use.** Notes 7.2, Figure 7.3, four-steps table, "Two terminals on Windows" · Lab: daytime server and client · Exam: Q5, Q7, Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.3 Clients, servers and complete messages

*45 min · Sessions 2–3 · Hard*

::: keyidea
Client and server are **roles of programs**, not kinds of computers. TCP delivers a **byte stream**, not messages: the protocol marks message ends; the program reads to there.
:::

**Open with.** The daytime server speaks once and hangs up; a price server hears, answers, hears again. How does each side know the other finished?

**Board example.** Figure 7.4: name each arrow's socket. Live `socketpair()`: `sendall(b"milk tea\n")`, `recv(4)` → `b'milk'`, `recv(1024)` → `b' tea\n'`; two quick `sendall()`s arrive as `b'momo\nchowmein\n'`; after `a.close()`, `recv()` → `b''`. `netline.py`: join parts until `\n`, stop on `b""`, decode last. `line_test.py`: `'milk tea\n'`, `'\n'`, `''`.

**Ask the class.**

1. ConcepTest 3: "One `a.sendall(b"milk tea\n")` on a real network; the first `b.recv(1024)`…" → **B, returns the whole message or only its first part**. A: one `sendall()` = one `recv()`. C: `b""` means "closed", not "nothing yet". D: confuses TCP with UDP.
2. "`read_line()` without the `b""` test?" → **loops for ever**: `b""` keeps coming and never ends with `\n`.
3. "Why join before `decode()`?" → **a part may cut a 3-byte Nepali character: UnicodeDecodeError**.

::: misconception
"My `recv(1024)` always works." On localhost short messages nearly always arrive whole. Set `1024` to `4` in a `netline.py` copy: price programs still work as the loop joins; one `recv()` would fail.
:::

**In-class activity (15 min, "The paper network", groups of four).** Strips hold four letters. Round 1: `momo`, `tea`, `thukpa`, no marks. Agree an end rule; Round 2: `lassi`, `tea`, `veg momo`. Link problems to `recv()`; a pause is *not* a good rule.

**Check before moving on.** "`b""` from `recv()` means?" (the other side has closed)

**Assign.**

- **Easy:** Practice Q4, Q8.
- **Core:** Practice Q10. *Rubric (5): stream without marks (1), part or two together (1), `b""` (1), loop joining, decoding last (2).*
- **Stretch:** Practice Q12: echo server and client, with diagram.

**Use.** Notes 7.3, Figure 7.4, protocol table, `netline.py` · Interactive: A client and a server talk · Exam: Q4, Q8, Q10, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.4 The client program

*25 min · Session 3 (lab) · Medium*

::: keyidea
A client connects, then repeats "send one request, read one complete reply", and treats a refused or broken connection as a normal event to handle.
:::

**Open with.** A hostel student wants one price after another, and a clear message, not a traceback, when the server is off. Run `price_client.py` with **no server** first: `No server on port 8020 - start the server first.`

**Board example.** Walk Figure 7.5. Then give `price_server.py` ready-made and run: `milk tea` → `Rs 35`, `pizza` → `Not on the menu`, `quit`. Stress four points: `item + "\n"` follows the protocol; an empty reply means the server closed; leaving `with` closes the socket (the word `quit` is never sent); `except ConnectionRefusedError` comes before `except ConnectionError`, child first.

**Ask the class.**

1. "The user just presses Enter. Safe?" → **yes: the server reads `"\n"`, not `""`, and replies `Not on the menu`**. "It disconnects" means they confuse an empty line with the end.
2. "Why is `except ConnectionError` before `except ConnectionRefusedError` a mistake?" → **the parent catches the child first; the user sees "Connection lost" instead of "start the server first"**.
3. "Client on port 8021, server on 8020?" → **`No server on port 8021 - start the server first.`** The message suggests one cause; a wrong port is another.

::: misconception
"The client should wait until the server starts." `connect()` does not wait; it fails. Catch the **exception class**, never the message text: Linux and Windows word it differently.
:::

**Check before moving on.** "Why does the client add `"\n"` to each item?" (it marks the end of the message; without it both sides wait for ever)

**Assign.**

- **Easy:** Practice Q6.
- **Core:** The "Your turn" `price_list.py`: prices of `veg momo`, `chowmein`, `milk tea` in one connection, with `for` instead of `input()`. *Rubric: connect and refused handler (1), `\n` added and encoded (1), `read_line()` per item (1), aligned output (1).*
- **Stretch:** Practice Q9, if not done in 7.2.

**Use.** Notes 7.4, Figure 7.5, error-message table · Lab: price client · Exam: Q6, Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.5 The server program

*60 min · Session 4 (lab) · Hard*

::: keyidea
A general server's **outer loop** accepts clients; its **inner loop** answers one client until `recv()` returns `b""`. The waiting socket never carries data; each client gets its own `conn`.
:::

**Open with.** The daytime server stopped after three clients. A real one runs all day, survives bad clients, yet stops on demand. How?

**Board example.** `price_server.py` with Figure 7.6; students colour the two loops. `make_reply()` knows prices, not sockets. Three windows: server, two clients; a second server gets "address in use". `os.name` test: SO_REUSEADDR allows quick restart on Linux/macOS, means something else on Windows, so skip it there. `settimeout(1)`: Ctrl+C works on Windows during `accept()`.

**Ask the class.**

1. ConcepTest 4: "Client A is connected and thinking. B asks for `milk tea`. B sees?" → **C, `Connected`, then nothing until A leaves**. A: busy server refuses. B: needs threads (Unit 8). D: new replaces old.
2. "Exam room numbers, not prices: which lines change?" → **`MENU`, `make_reply()` and the "ready" message**; socket code and protocol stay.
3. "Sita gets WinError 10048. Why?" → **port in use, likely an old server in another window; stop it or change `PORT` in both programs**.

::: misconception
"After `accept()`, the server socket is busy with this client." The receptionist hands over the call, waits again. Closing `conn` ends one conversation; closing the server socket ends the service.
:::

**In-class activity (12 min, pairs).** Practice Q14 (a): find five mistakes in `thukpa_buggy.py` by reading only.

**Check before moving on.** "Outer loop's job? Inner loop's?" (takes clients; answers one client's requests)

**Assign.**

- **Easy:** Practice Q11; "Your turn" `menu` request.
- **Core:** "Word server" (pairs, 1 week): `WORD`, `ADD`, `COUNT` over `netline.py`; two clients in turn. *Rubric (10): protocol table (2), two loops and `b""` test (3), no-server message (1), separate reply function (2), Nepali sample run (1), explanation (1).*
- **Stretch:** Practice Q13: library server with a class.

**Use.** Notes 7.5, Figure 7.6, "Address already in use" table · Interactive: A client and a server talk · Lab: price server · Exam: Q11, Q13, Q14.
