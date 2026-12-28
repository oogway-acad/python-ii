"""Verify every code example and printed output in Unit 7 (Network Programming).

Code is read from unit-07.md itself, so the notes and this script cannot drift.

* `>>>` sessions are replayed (tracebacks: last line only);
* scripts without a network partner are run and compared with the next text block;
* a text block after "Terminal N, running `x.py`" is the exact output of x.py in
  a SCENARIO below: the real server runs in one process, real clients in others;
* the ports in the notes are replaced by free ones, and put back in the output;
* the time differs on every run: its format is checked and it must be now.

Only 127.0.0.1 is used. Nothing here tests Windows behaviour or Windows error texts. Run with Python 3.10+; the notes show Python 3.12 on Linux.
"""
import code
import contextlib
import io
import os
import re
import signal
import socket
import subprocess
import sys
import tempfile
import textwrap
import time
from pathlib import Path

md = (Path(__file__).parent / "unit-07.md").read_text(encoding="utf-8")
FENCE = re.compile(r"^[ \t]*```(\w*)\n(.*?)^[ \t]*```[ \t]*\n", re.S | re.M)
blocks = [(m[1], textwrap.dedent(m[2]), m.start()) for m in FENCE.finditer(md)]
done = set()
checked = {"repl": 0, "script": 0, "terminal": 0}
_tmp = tempfile.TemporaryDirectory()
TMP = Path(_tmp.name)
ENV = dict(os.environ, PYTHONUTF8="1", PYTHONUNBUFFERED="1", PYTHONDONTWRITEBYTECODE="1")
PORTS = {}


def need(text):
    assert text in md, f"not in notes: {text!r}"


def new_ports():
    """Map each port in the notes to a free one."""
    socks = [socket.socket() for _ in ("8013", "8020", "8030")]
    for old, s in zip(("8013", "8020", "8030"), socks):
        s.bind(("127.0.0.1", 0))
        PORTS[old] = str(s.getsockname()[1])
    for s in socks:
        s.close()


def swap(text, back=False):
    for old, new in PORTS.items():
        text = re.sub(rf"\b{new}\b", old, text) if back else re.sub(rf"\b{old}\b", new, text)
    return text


# ---------- Scripts ----------------------------------------------------------
SRC = {}
for k, (lang, body, _) in enumerate(blocks):
    if lang == "python" and (m := re.match(r"# (\w+\.py) - ", body)):
        assert m[1] not in SRC, m[1]
        assert m[1][:-3] not in sys.stdlib_module_names, f"{m[1]} hides a standard module"
        SRC[m[1]] = (k, body)

ECHO = ("import builtins, runpy, sys\n_i = builtins.input\n"
        "def echo(p=''):\n    s = _i(p); print(s); return s\n"
        "builtins.input = echo\nrunpy.run_path(sys.argv[1], run_name='__main__')\n")


def start(name, src=None):
    (TMP / "_run.py").write_text(ECHO)
    (TMP / "netline.py").write_text(SRC["netline.py"][1], encoding="utf-8")
    (TMP / name).write_text(swap(src or SRC[name][1]), encoding="utf-8")
    return subprocess.Popen([sys.executable, "_run.py", name], cwd=TMP, env=ENV, text=True, encoding="utf-8",
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def finish(p, typed=(), rc=0):
    out, err = p.communicate("".join(t + "\n" for t in typed), timeout=15)
    assert p.returncode == rc and (rc or not err), (p.args, p.returncode, out, err)
    return swap(out, back=True) if not rc else swap(err, back=True)


@contextlib.contextmanager
def server(name, src=None, out=None):
    """Start a server, wait for its first line, yield it; its whole output goes to out."""
    p = start(name, src)
    try:
        first = p.stdout.readline()
        assert first, p.stderr.read()
        yield p
        if p.poll() is None and "while True:" in SRC[name][1] and name != "echo_server.py":
            p.send_signal(signal.SIGINT)
        rest, err = p.communicate(timeout=15)
        if "KeyboardInterrupt" in err:
            assert name == "thukpa_fixed.py", err          # has no handler, as its note implies
        else:
            assert p.returncode == 0 and not err, err
        if out is not None:
            out.append(swap(first + rest, back=True))
    finally:
        p.kill()
        p.communicate()


# ---------- 1. Terminal blocks, in scenarios ---------------------------------
terminal = {}
for k, (lang, body, pos) in enumerate(blocks):
    before = md[:pos].rstrip().splitlines()[-1]
    if lang == "text" and (m := re.match(r"Terminal \d, running `(\w+\.py)`.*:$", before)):
        terminal.setdefault(m[1], []).append((k, body))


def shows(name, n, actual):
    """The n-th Terminal block of script `name` is exactly `actual`."""
    k, body = terminal[name][n]
    assert body == actual, f"{name}:\n--- notes ---\n{body}\n--- real ---\n{actual}"
    done.add(k)
    checked["terminal"] += 1


def typed_in(name, n):
    return re.findall(r"^Item: (.*)$", terminal[name][n][1], re.M)


CTIME = re.compile(r"Server says: (\w{3} \w{3} [ \d]\d \d\d:\d\d:\d\d \d{4})\n")


def check_time(text, now=True):
    m = CTIME.fullmatch(text)
    assert m, text
    t = time.strptime(m[1])                       # fails if the format is wrong
    assert time.asctime(t) == m[1]                # the weekday fits the date
    if now:
        assert abs(time.mktime(t) - time.time()) < 10, text


# daytime server: three clients; the server ends by itself
new_ports()
out = []
with server("daytime_server.py", out=out):
    for _ in range(3):
        check_time(finish(start("daytime_client.py")))
shows("daytime_server.py", 0, out[0])
k, sample = terminal["daytime_client.py"][0]
check_time(sample, now=False)
done.add(k)
checked["terminal"] += 1

# 7.5: on Linux a quick restart of daytime_server.py (no option) fails
if sys.platform == "linux":
    msg = finish(start("daytime_server.py"), rc=1).splitlines()[-1]
    assert msg == "OSError: [Errno 98] Address already in use", msg
    need(f"| Linux | `{msg}` |")

new_ports()
out = []
with server("hello_server.py", out=out):
    shows("daytime_client.py", 1, finish(start("daytime_client.py")))
shows("hello_server.py", 0, out[0])

new_ports()
with server("daytime_server.py"):
    shows("save_time.py", 0, finish(start("save_time.py")))
    saved = (TMP / "times.txt").read_text(encoding="utf-8")
    check_time("Server says: " + saved)
    finish(start("save_time.py"))
    assert len((TMP / "times.txt").read_text(encoding="utf-8").splitlines()) == 2
    finish(start("daytime_client.py"))
new_ports()
(TMP / "times.txt").unlink()
shows("save_time.py", 1, finish(start("save_time.py")))
assert not (TMP / "times.txt").exists()

# price server: no server, two clients, then Ctrl+C
new_ports()
shows("price_client.py", 1, finish(start("price_client.py")))
msg = finish(start("daytime_client.py"), rc=1).splitlines()[-1]
if sys.platform == "linux":
    assert msg == "ConnectionRefusedError: [Errno 111] Connection refused"
    need(f"| Linux | `{msg}` |")
out = []
with server("price_server.py", out=out):
    for n in (0, 2):
        shows("price_client.py", n, finish(start("price_client.py"), typed_in("price_client.py", n)))
shows("price_server.py", 0, out[0])
# restart at once works, because of SO_REUSEADDR; a second copy still fails
with server("price_server.py"):
    assert "Address already in use" in finish(start("price_server.py"), rc=1) or sys.platform != "linux"
    shows("price_list.py", 0, finish(start("price_list.py")))
    # Enter alone is safe (7.4, answer 1)
    assert "Item: \nServer: Not on the menu\n" in finish(start("price_client.py"), ["", "quit"])
    addr = ("127.0.0.1", int(PORTS["8020"]))
    # 7.5: the second client is connected but waits until the first has left
    with socket.create_connection(addr) as two_hold:
        two_hold.sendall(b"milk tea\n")
        assert two_hold.recv(99) == b"Rs 35\n"
        with socket.create_connection(addr) as second:
            second.sendall(b"chowmein\n")
            second.settimeout(1.5)
            try:
                raise AssertionError(second.recv(99))
            except TimeoutError:
                pass
            two_hold.close()
            second.settimeout(5)
            assert second.recv(99) == b"Rs 120\n"
    # a request cut in the middle of a character is joined
    with socket.create_connection(addr) as c:
        for part in ("चिया\n".encode()[:4], "चिया\n".encode()[4:]):
            c.sendall(part)
            time.sleep(0.05)
        assert c.recv(99) == b"Not on the menu\n"
    # bad bytes and a reset connection do not stop the server
    with socket.create_connection(addr) as c:
        c.sendall(b"\xff\n")
        assert c.recv(99) == b""
    c = socket.create_connection(addr)
    c.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, b"\1\0\0\0\0\0\0\0")
    c.sendall(b"mil")
    time.sleep(0.1)
    c.close()                                      # reset, like a lost client
    with socket.create_connection(addr) as c:
        c.sendall(b"milk tea\n")
        assert c.recv(99) == b"Rs 35\n"
# the server dies while a client is connected: a clear message, no traceback
new_ports()
with server("price_server.py") as p:
    cl = start("price_client.py")
    assert cl.stdout.readline().startswith("Connected")
    time.sleep(0.3)
    p.send_signal(signal.SIGINT)
    p.wait(10)
    msg = finish(cl, ["milk tea", "quit"])
    assert "The server closed the connection." in msg or "Connection lost:" in msg, msg

# a client that vanishes gives TimeoutError in recv(): every server goes on.
# (Simulated: the first read_line() call raises it, as a cut network link would.)
VANISH = ("import netline\n_real = netline.read_line\ndef _first(sock):\n    netline.read_line = _real\n"
          "    globals()['read_line'] = _real\n    raise TimeoutError(110, 'Connection timed out')\n"
          "netline.read_line = _first\n")
for name in ("price_server.py", "library_server.py", "thukpa_fixed.py"):
    new_ports()
    out = []
    with server(name, VANISH + SRC[name][1], out):
        addr = ("127.0.0.1", int(PORTS["8020"]))
        with socket.create_connection(addr, 5) as c:
            assert c.recv(99) == b""
        with socket.create_connection(addr, 5) as c:
            c.sendall(b"momo\n")
            assert c.recv(99).endswith(b"\n")
    assert "Client lost: [Errno 110] Connection timed out\n" in out[0], out

new_ports()
out = []
with server("echo_server.py", out=out):
    shows("echo_client.py", 0, finish(start("echo_client.py")))
shows("echo_server.py", 0, out[0])

new_ports()
with server("library_server.py"):
    shows("price_client.py", 3, finish(start("price_client.py"), typed_in("price_client.py", 3)))
    # state is shared with the next client
    assert "Server: 0 free" in finish(start("price_client.py"), ["find learning python", "", "quit"])
new_ports()
with server("thukpa_fixed.py"):
    shows("price_client.py", 4, finish(start("price_client.py"), typed_in("price_client.py", 4)))
for name, items in terminal.items():
    assert all(k in done for k, _ in items), name

# ---------- 2. Scripts without a partner -------------------------------------
for name in ("line_test.py", "menu_reply.py"):
    k = SRC[name][0]
    assert finish(start(name)) == blocks[k + 1][1], name
    done.add(k + 1)
checked["script"] = len(SRC)
done.update(k for k, _ in SRC.values())

# 7.3, the limit: a line cut short by a close is returned without its newline
ns = {}
exec(SRC["netline.py"][1], ns)
a, b = socket.socketpair()
a.sendall(b"milk t")
a.close()
assert ns["read_line"](b) == "milk t"
b.close()

# ---------- 3. Replay every >>> session --------------------------------------
for k, (lang, body, _) in enumerate(blocks):
    if ">>> " not in body:
        continue
    console = code.InteractiveConsole({"__name__": "__main__"})
    lines, i = body.rstrip("\n").splitlines(), 0
    while i < len(lines):
        src, buf = lines[i], io.StringIO()
        assert src.startswith(">>> "), src
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            console.push(src[4:])
        i += 1
        exp = []
        while i < len(lines) and not lines[i].startswith(">>>"):
            exp.append(lines[i])
            i += 1
        act = buf.getvalue().rstrip().splitlines()
        if exp and exp[0].startswith("Traceback"):
            exp, act = exp[-1:], act[-1:]
        assert exp == act, (src, exp, act)
    done.add(k)
    checked["repl"] += 1


# ---------- 4. Other claims --------------------------------------------------
def error_of(f):
    try:
        f()
    except Exception as e:  # noqa: BLE001
        return type(e)
    raise AssertionError("expected an error")


with socket.socket() as s:
    assert error_of(lambda: s.bind("127.0.0.1", 8020)) is TypeError
    s.bind(("127.0.0.1", 0))
    assert error_of(s.accept) is OSError           # Q14: no listen()
assert issubclass(ConnectionRefusedError, ConnectionError) and issubclass(ConnectionError, OSError)
assert issubclass(ConnectionResetError, ConnectionError) and socket.timeout is TimeoutError
assert error_of(lambda: "चिया".encode()[:4].decode()) is UnicodeDecodeError
assert error_of(lambda: ().recv) is AttributeError and "thukpa" != b"thukpa"
if sys.platform == "linux" and os.geteuid() and int(Path("/proc/sys/net/ipv4/ip_unprivileged_port_start").read_text()) > 13:
    with socket.socket() as s:
        assert error_of(lambda: s.bind(("127.0.0.1", 13))) is PermissionError
# 7.3 try; b"" comes again and again; recv() waits when there is nothing yet
a, b = socket.socketpair()
a.sendall(b"veg momo\n")
assert (b.recv(5), b.recv(5)) == (b"veg m", b"omo\n")
b.settimeout(0.1)
assert error_of(lambda: b.recv(5)) is TimeoutError
# 7.5: conn does not inherit the timeout of the waiting socket
a.close()
assert [b.recv(5) for _ in range(3)] == [b""] * 3
b.close()
with socket.socket() as s:
    s.bind(("127.0.0.1", 0))
    s.listen()
    s.settimeout(1)
    with socket.create_connection(s.getsockname()):
        conn, _ = s.accept()
        assert conn.gettimeout() is None
        conn.close()
# Q7 (free port), and the function of Q10 is the one in netline.py
for k, (lang, body, _) in enumerate(blocks):
    if lang == "python" and body.startswith("import socket\nserver = "):
        assert '("127.0.0.1", 9000)' in body
        new_ports()
        (TMP / "q7.py").write_text(body.replace("9000", PORTS["8013"]) + "print(address[0])\nconn.close()\n")
        p = subprocess.Popen([sys.executable, "q7.py"], cwd=TMP, stdout=subprocess.PIPE, text=True)
        for _ in range(50):
            try:
                socket.create_connection(("127.0.0.1", int(PORTS["8013"]))).close()
                break
            except ConnectionRefusedError:
                time.sleep(0.1)
        assert p.communicate(timeout=10)[0] == "127.0.0.1\n"
        done.add(k)
    elif lang == "python" and body.startswith("def read_line(sock):"):
        original = SRC["netline.py"][1].split("\n", 1)[1]
        assert body == re.sub(r'\n +""".*?"""| +# closed.*', "", original)
        done.add(k)
    elif lang == "python" and body.startswith('if os.name == "posix":'):
        assert all(line.strip() in SRC["price_server.py"][1].replace("                  # Linux and macOS, not Windows", "")
                   for line in body.splitlines())
        done.add(k)
    elif lang == "text" and body.startswith("Server                          Client"):
        done.add(k)                                # a diagram, not output

# Q14: the mistakes, met one after another as the model answer says
def buggy(src, send=None):
    """Run src with one client; return (what the client got, last error line)."""
    new_ports()
    p = start("thukpa_buggy.py", src)
    got = None
    if send:
        for _ in range(50):
            try:
                c = socket.create_connection(("127.0.0.1", int(PORTS["8020"])), 1)
                break
            except ConnectionRefusedError:
                time.sleep(0.1)
        with c:
            c.sendall(send)
            try:
                got = c.recv(99)
            except (TimeoutError, ConnectionError) as e:
                got = type(e)
        time.sleep(0.2)
        if p.poll() is None:
            p.kill()                               # it loops for ever on b""
            return got, "still running"
    return got, p.communicate(timeout=10)[1].splitlines()[-1]


step = SRC["thukpa_buggy.py"][1]
assert buggy(step)[1].startswith("TypeError")
step = step.replace('bind("127.0.0.1", 8020)', 'bind(("127.0.0.1", 8020))')
assert buggy(step)[1].startswith("OSError")
step = step.replace("conn = server", "server.listen()\nconn = server")
assert buggy(step, b"thukpa")[1] == "AttributeError: 'tuple' object has no attribute 'recv'"
step = step.replace("conn = server", "conn, address = server")
assert buggy(step, b"thukpa") == (TimeoutError, "still running")
step = step.replace('== "thukpa"', '== b"thukpa"')
assert buggy(step, b"thukpa")[1] == "TypeError: a bytes-like object is required, not 'str'"
step = step.replace('send("Rs 200")', 'sendall(b"Rs 200")')
assert buggy(step, b"thukpa") == (b"Rs 200", "still running")

# ---------- 5. Nothing left unchecked ----------------------------------------
left = [b.splitlines()[0] for k, (l, b, _) in enumerate(blocks) if l != "mermaid" and k not in done]
assert not left, f"blocks not verified: {left}"
assert md.count("[verify]") == 0
print(f"unit-07.verify.py ({sys.version.split()[0]}): all checks passed {checked}")
