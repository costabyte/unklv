import sys

SIGNATURE = b"\x06\x0e\x2b\x34"  # SMPTE universal label
FRAME_SIZES = (120000, 144000)  # NTSC and PAL frame sizes

def unklv(src, dst):
    frames = 0

    with open(src, "rb") as in_file, open(dst, "wb") as out_file:
        while True:
            offset = in_file.tell()
            key = in_file.read(16)
            if not key:
                break
            if len(key) < 16:
                sys.stderr.write(f"truncated key at offset {offset}\n")
                break
            if key[:4] != SIGNATURE:
                sys.stderr.write(f"unexpected key at offset {offset}: {key.hex()}\n")
                break

            b = in_file.read(1)
            if not b:
                sys.stderr.write(f"truncated length at offset {in_file.tell()}\n")
                break
            b = b[0]
            if b == 0x80:
                sys.stderr.write("indefinite BER length is not supported!\n")
                break
            if b & 0x80:  # long form
                n = b & 0x7f
                raw = in_file.read(n)
                if len(raw) < n:
                    sys.stderr.write(f"truncated length at offset {in_file.tell()}\n")
                    break
                length = int.from_bytes(raw, "big")
            else:  # short form
                length = b

            value = in_file.read(length)
            if len(value) < length:
                sys.stderr.write(f"truncated frame at offset {offset}, dropped!\n")
                break

            if length in FRAME_SIZES:
                out_file.write(value)
                frames += 1

    return frames

def main():
    if len(sys.argv) != 3:
        sys.exit("usage: py unklv.py input.dvd output.dv")
    frames = unklv(sys.argv[1], sys.argv[2])
    print(f"wrote {frames} frames")

if __name__ == "__main__":
    main()
