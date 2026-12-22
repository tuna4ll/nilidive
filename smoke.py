# plays a few seconds in a fake terminal: smoke.py ./nili-dive
import os, pty, select, sys, termios, time

pid, fd = pty.fork()
if pid == 0:
    os.execv(sys.argv[1], [sys.argv[1]])
before = termios.tcgetattr(fd)[:4]
keys = [(2, b"\r"), (3.5, b"s"), (4, b" "), (4.5, b"\x1b[C"), (5, b"u"), (7, b"q"), (7.5, b"q")]
out, start = b"", time.time()
while time.time() - start < 20:
    if select.select([fd], [], [], 0.02)[0]:
        try:
            part = os.read(fd, 1 << 16)
        except OSError:
            break
        if not part:
            break
        out += part
        if b"\x1b[6n" in part:
            os.write(fd, b"\x1b[30;100R")
    if keys and time.time() - start > keys[0][0]:
        os.write(fd, keys.pop(0)[1])
else:
    os.kill(pid, 9)
    sys.exit("it did not quit")
code = os.waitstatus_to_exitcode(os.waitpid(pid, 0)[1])
frames = out.count(b"\x1b[?2026h")
print(f"exit {code}, {frames} frames")
assert code == 0 and frames > 100
for want in (b"3 rewinds", b"Rewinding", b"2 rewinds", b"Paused"):
    assert want in out, want
assert out.rstrip().endswith(b"\x1b[?1049l"), "the terminal was left broken"
