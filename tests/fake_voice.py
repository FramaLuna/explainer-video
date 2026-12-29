"""An offline voice command. The current directory must be the definition folder."""
import json
import math
import os
from pathlib import Path
import struct
import sys
import time


def tone(fmt="pcm16", rate=22050, channels=1, extent=None):
    bits = int(fmt[-2:])
    kind = 3 if fmt.startswith("float") else 1
    width = channels * bits // 8
    extra = b""
    if fmt.startswith("ext"):
        extra = struct.pack("<HHII", 22, bits, 3, kind) + bytes.fromhex("00001000800000aa00389b71")
        kind = 65534
    header = struct.pack("<HHIIHH", kind, channels, rate, rate * width, width, bits) + extra
    data = bytearray()
    for i in range(rate // 2):
        x = 0 if fmt == "mute16" else .3 * math.sin(2 * math.pi * 440 * i / rate)
        if rate == 96000:
            x += .4 * math.sin(2 * math.pi * 30000 * i / rate)
        if kind == 3:
            sample = struct.pack("<f" if bits == 32 else "<d", x)
        else:
            sample = int(x * (1 << (bits - 1))).to_bytes(bits // 8, "little", signed=True)
        data.extend(sample + bytes(width - len(sample)))
    chunks = (b"WAVEJUNK\x01\0\0\0X\0fmt " + struct.pack("<I", len(header)) + header +
              b"data" + struct.pack("<I", len(data) if extent is None else extent) + data)
    return b"RIFF" + struct.pack("<I", len(chunks)) + chunks


def main(mode, *args):
    if mode == "jobs":
        jobs = [json.loads(line) for line in Path(args[0]).read_bytes().splitlines()]
    else:
        output, language, *values = args
        if mode == "file":
            text = Path(values[0]).read_bytes().decode()
        elif mode == "arg":
            assert values[0].startswith("text=")
            text = values[0][5:]
        else:
            text = sys.stdin.buffer.read().decode()
        jobs = [dict(output=output, language=language, text=text)]
    # Parallel calls would overwrite each other in a shared file on Windows.
    Path("calls").mkdir(exist_ok=True)
    Path(f"calls/{time.time_ns():020}-{os.getpid()}").write_text(json.dumps(jobs), encoding="utf8")
    for job in jobs:
        text = job["text"]
        path = Path(job["output"])
        if text.startswith("format "):
            _, fmt, rate, channels, extent = text.split()
            path.write_bytes(tone(fmt, int(rate), int(channels), int(extent)))
        elif text.startswith("error"):
            print("noise\n" * 10 + os.environ["FAKE_SECRET"] + " last diagnostic", file=sys.stderr)
            if text == "error silent":
                path.write_bytes(tone("mute16"))
            elif text == "error empty":
                path.touch()
            elif text == "error invalid":
                path.write_bytes(b"invalid format")
            elif text.startswith("error exit"):
                sys.exit(17)
        else:
            path.write_bytes(tone())


if __name__ == "__main__":
    main(*sys.argv[1:])
