# Unit 7: Network Programming — Teacher Guide

## At a glance
**Hours:** 4 (four 60-minute sessions). Sessions 2 to 4 need the computer lab, one PC for each pair. No internet is needed: every program uses `127.0.0.1`, the PC itself.

**Learning objectives**
1. Explain IP address, port, protocol, localhost and socket; distinguish TCP from UDP.
2. Convert between `str` and `bytes` with `encode()` and `decode()`.
3. Describe the order of socket calls in a server and in a client.
4. Write a daytime server and a client that reads its whole reply.
5. Design a small protocol, and build a client and a server that handle many requests.
6. Diagnose common network errors on Windows and Linux.

**Hardest ideas**
- **A silent server is not a broken server.** It is waiting in `accept()` (7.2 misconception).
- **There are two sockets in the server:** one waits for callers, one talks to this client (7.2, 7.5 misconception).
- **`recv()` gives bytes, not messages** (7.3). On one PC the mistake stays hidden, so students do not believe it.

**Try this on one Windows lab PC before Session 2.** Nothing in this unit was run on Windows. The programs were tested on Linux; the Windows messages and the Ctrl+C behaviour come from documentation.
1. **The folder.** Put `netline.py`, `price_server.py` and `price_client.py` in **one** folder. Both programs import `netline`; without it there is a ModuleNotFoundError. Check that Notepad did not save it as `netline.py.txt`.
2. **Two Command Prompt windows.** Open both as in 7.2, "Two terminals on Windows". Start `py price_server.py` in the first and `py price_client.py` in the second. Ask for `milk tea`, then type `quit`.
3. **The firewall.** With `127.0.0.1` Windows should not ask anything. If a question appears, choose Cancel and check that the client still works (7.5, "The Windows firewall"). If it does not work, speak to the lab administrator before the session.
4. **Ctrl+C.** With no client connected, press Ctrl+C in the server window. `Server stopped` should appear in about one second. Then start again, leave a client connected and silent, and press Ctrl+C: probably nothing happens until the client leaves. Try **Ctrl+Break**. If the keyboard has no Break key, close the window.
5. **The daytime server has no timeout**, so Ctrl+C may do nothing while it waits. Run the client until three clients are served, use Ctrl+Break, or close the window.

**Run servers in Command Prompt, not in IDLE.** One IDLE Shell runs one program at a time.

**Language tip:** keep these on the board. *Server = waits and answers.* *Client = calls and asks.* *Bind = take a port.* *Accept = answer the call.* *Block = wait.* *Refused = nobody is listening there.*

## Session plan

### Session 1 (60 min): Addresses, ports, TCP and bytes (7.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-6 | Retrieval starter: the 3 "Check yourself" questions; Q1 (`readline()`) comes back in 7.3 | Before you start |
| 6-10 | Hook: one canteen, many hostel computers, and a price that changes in one place | The big picture |
| 10-23 | Hostel, room and door: IP address, port, socket. Figure 7.2; then `127.0.0.1` | 7.1 |
| 23-28 | 7.1 "Check yourself" Q3 in pairs: the friend's laptop | 7.1 |
| 28-36 | TCP and UDP: phone call and postcard. Pairs choose for a payment, a live call, a file, exam marks | 7.1, TCP and UDP |
| 36-48 | `encode()` and `decode()`; `len("मोमो")`; the `socketpair()` example. Let the TypeError happen | 7.1, Text must become bytes |
| 48-53 | ConcepTest 1: vote, pair discussion, re-vote | 7.1 |
| 53-60 | Exit ticket, Session 1. Homework: "Your turn", `"Tea चिया"` | |

### Session 2 (60 min, lab): The daytime server (7.2, 7.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 7.1 "Check yourself" Q1 and Q2 | 7.1 |
| 5-15 | Play the four steps as a phone call (see "Common sticking points"); the table of four steps | 7.2 |
| 15-33 | Two windows: run `daytime_server.py` and `daytime_client.py`. Wait until every pair sees `Client 1 served`. Then explain the code with Figure 7.3 | 7.2 |
| 33-38 | ConcepTest 2. Then everyone tests it: start the client first | 7.2, 7.4 |
| 38-49 | "Your turn": `hello_server.py`, with the client unchanged | 7.2 |
| 49-55 | Roles of client and server; Figure 7.4. Name the socket in each arrow | 7.3 |
| 55-60 | Exit ticket, Session 2 | |

### Session 3 (60 min, lab): Complete messages and the client (7.3, 7.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 7.2 "Check yourself" Q3 | 7.2 |
| 5-20 | In-class activity: "The paper network" (see below) | 7.3 |
| 20-31 | The `recv(4)` session; `netline.py` and `line_test.py` | 7.3 |
| 31-36 | ConcepTest 3 | 7.3 |
| 36-50 | `price_client.py` with Figure 7.5. Run it with no server, then with `price_server.py`, which you give ready-made | 7.4 |
| 50-55 | 7.4 "Check yourself" Q1 and Q3: predict, then test | 7.4 |
| 55-60 | Exit ticket, Session 3. Homework: the `price_list.py` "Your turn" | |

### Session 4 (60 min, lab): The server program and unit review (7.5)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 7.3 "Check yourself" Q1 | 7.3 |
| 5-18 | Read `price_server.py` with Figure 7.6. Students mark the outer loop and the inner loop in two colours; follow one request on the interactive page "A client and a server talk" | 7.5 |
| 18-23 | ConcepTest 4: vote first | 7.5 |
| 23-29 | Test it with three windows: one server, two clients | 7.5, Two clients |
| 29-36 | Start the server a second time in another window: the port is in use. Read the message. Why does the program test `os.name`? | 7.5 |
| 36-41 | Stop the server with Ctrl+C; the timeout | 7.5, Stopping a waiting server |
| 41-53 | Pairs: Practice Q14 (a), the classmate's `thukpa_buggy.py`. Find five mistakes by reading only | Q14 |
| 53-55 | Set the assignment; point to the marking points of Q12 and Q13 | Q12, Q13 |
| 55-60 | Exit ticket, Session 4. Homework: the `menu` "Your turn" | |

If you run late, shorten TCP and UDP in Session 1 and give `hello_server.py` as homework. Do not cut "The paper network" or the two-client test.

**Do not plan a demo between two PCs.** It needs `0.0.0.0`, the server's real IP address, the firewall and permission, and it was not tested for this course (see Q14, after part (b)).

## ConcepTests
The outputs were checked on Linux with Python 3.12.

**ConcepTest 1.** What is printed?
```python
print(b"tea" == "tea", len("मो"), len("मो".encode("utf-8")))
```
A. `True 2 6`  B. `False 2 6`  C. `False 2 2`  D. `True 2 2`
**Answer: B.** A and D: think bytes and text are equal when they look alike. C and D: think that one character is always one byte; each Nepali character here takes 3.

**ConcepTest 2.** You start `daytime_client.py`. One minute later you start `daytime_server.py`. What does the client do?
A. It waits for the minute, then prints the time  B. It stops with an error before the server starts  C. It prints nothing and waits for ever  D. It starts the server by itself
**Answer: B**, a ConnectionRefusedError. A: thinks `connect()` waits for a missing server, as `accept()` waits for a client. C: confuses "nobody is listening" with "a server that does not answer". D: thinks the client and the server are one program.

**ConcepTest 3.** The other side calls `a.sendall(b"milk tea\n")` once, over a real network. Which sentence about the first `b.recv(1024)` is true?
A. It always returns the whole message  B. It returns the whole message or only its first part  C. It may return `b""`, if nothing has arrived yet  D. It may return the last part before the first part
**Answer: B.** A: thinks one `sendall()` matches one `recv()`. C: thinks `b""` means "nothing yet"; it means "closed". D: confuses TCP with UDP; TCP keeps the order.

**ConcepTest 4.** `price_server.py` is running. Client A is connected, and its user is thinking. Client B starts and asks for `milk tea`. What does B's user see?
A. `No server on port 8020`  B. `Connected`, then `Rs 35` at once  C. `Connected`, then nothing until A leaves  D. The price, because A is disconnected
**Answer: C.** A: thinks a busy server refuses new clients. B: thinks one server serves everybody at the same moment; that needs threads (Unit 8). D: thinks a new client takes the place of the old one.

## In-class activity
**"The paper network"** (15 min, Session 3, groups of four)

In each group: a sender, a receiver and two carriers. The sender and the receiver sit back to back and may not speak. Each group needs a sheet of paper torn into small strips.

**Rule of the network:** one strip holds **at most four letters**. The carriers take the strips in the right order. They may give one strip at a time, or two together.

1. **Round 1 (4 min).** The sender sends the orders `momo`, `tea` and `thukpa`, one after another, with no spaces and no other signs. The receiver raises a hand when an order is complete and says it aloud.
2. **Agree (3 min).** The group makes a rule so that the receiver always knows where an order ends. Write the rule on paper.
3. **Round 2 (4 min).** Send `lassi`, `tea` and `veg momo` with the new rule.
4. **Discuss (4 min).** What went wrong in Round 1? Which rule did each group choose?

**Expected output**

| What the group sees | The same thing in Python |
|---|---|
| `thukpa` arrives as `thuk` and `pa` | `recv()` returns a part |
| `tea` and `thuk` arrive together, and it is not clear where `tea` ends | two messages in one `recv()` |
| No more strips come: is the sender slow, or finished? | `recv()` waits; only `b""` means "finished" |
| Rule "put `/` after each order" | our protocol: `\n` at the end |
| Rule "write the number of letters first" | also correct; some real protocols do this |

A pause is *not* a good rule: the network may also be slow. Now open `netline.py`. Its loop is what the receiver did in Round 2: join the parts until the end mark arrives.

## Exit ticket
**Session 1**
1. What does an IP address find, and what does a port find? *(the computer; the program)*
2. `s.sendall("Namaste")` fails. Correct it. *(`s.sendall("Namaste".encode("utf-8"))`)*

**Session 2**
1. Put in order: `accept`, `bind`, `socket`, `listen`. *(socket, bind, listen, accept)*
2. Which two things does `accept()` return? *(a new socket for this client, and the client's address)*

**Session 3**
1. What does `b""` from `recv()` mean? *(the other side has closed)*
2. Why does the client add `"\n"` to each item? *(it marks the end of the message; without it both sides wait for ever)*

**Session 4**
1. What is the job of the outer loop, and of the inner loop? *(takes clients; answers one client's requests)*
2. A server cannot start because the port is in use. What do you check first? *(an old server in another window)*

## Common sticking points
- **The four steps.** Let a student be the server. *Buy a telephone* (`socket`), *get a number* (`bind`: write 8013 on the board), *switch it on* (`listen`), *wait* (`accept`). Another student calls. The server passes the call to a friend, who talks (`conn`), and then waits for the next call himself. The friend is the new socket.
- **"It hangs."** Ask: "Who is waiting for whom?" Let students point to the line where each program waits: `accept()`, `recv()` or `input()`. If both sides are in `recv()`, a `\n` is missing.
- **Wrong window.** Students type in the server window, or stop the server by mistake. Put the server window on the left, the client on the right, and type `title SERVER` in the first one before starting.
- **An old program is running.** After a change in `price_server.py`, the server must be stopped and started again; saving the file is not enough.
- **`No module named 'netline'`.** The file is in another folder, or its name is `netline.py.txt`. Turn on *File name extensions* in Windows Explorer.
- **"Address already in use" in Session 2.** On Linux, `daytime_server.py` cannot restart for about a minute after it has served clients. This is normal (7.5). On Windows, look for an old server window.
- **"My `recv(1024)` always works."** Change `1024` to `4` in a copy of `netline.py`. `line_test.py`, the price server and the price client still work, because the loop joins the parts. A program with a single `recv()` would fail.
- **Why decode last?** Show a Nepali word that is cut in the middle of a character:

  ```python
  # cut_letter.py - a Nepali word cut between two parts
  import socket

  a, b = socket.socketpair()
  a.sendall("मोमो\n".encode("utf-8"))
  part = b.recv(4)
  print(part)
  try:
      print(part.decode("utf-8"))
  except UnicodeDecodeError as e:
      print("UnicodeDecodeError:", e.reason)
  part += b.recv(1024)
  print(part.decode("utf-8").strip())
  a.close()
  b.close()
  ```

  ```text
  b'\xe0\xa4\xae\xe0'
  UnicodeDecodeError: unexpected end of data
  मोमो
  ```

  Four bytes are one whole character and the first byte of the next one. If Command Prompt shows boxes for the last line, only the display is at fault; run it in IDLE.

## Assignment idea
**"Word server"** (pairs, 1 week)
Write `word_server.py`, a small English-Nepali dictionary server, and `word_client.py`. Both use `netline.py` and `127.0.0.1`. The requests are `WORD water`, which gives `पानी` or `Not found`; `ADD tree रुख`, which stores a new word; and `COUNT`, which gives the number of words. Any other line gets a helpful reply. The words are in a dictionary, and one function makes the reply and knows nothing about sockets. The server continues after a client leaves.
- Submit the programs, the protocol as a table like the one in 7.3, and the text of both windows for a run with two clients, one after the other. The second client must ask for a word that the first one added.
- In 60-100 words: what does the second client see if the first one stays connected, and why?

**Rubric (10 marks):** protocol table, with the end of a message (2); server with two loops and the `b""` test (3); client with a clear message when there is no server (1); separate reply function, wrong requests answered (2); sample run with Nepali text (1); explanation (1).
