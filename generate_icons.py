"""Generate PWA app icons (stopwatch glyph) using only the Python stdlib."""
import math
import struct
import zlib

BG = (10, 10, 15)
CYAN = (0, 229, 255)
SURFACE = (19, 19, 26)


def dist_to_segment(px, py, ax, ay, bx, by):
    dx, dy = bx - ax, by - ay
    if dx == 0 and dy == 0:
        return math.hypot(px - ax, py - ay)
    t = max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


def render(size):
    s = size / 512.0
    cx, cy = 256 * s, 300 * s
    r_out, r_in = 190 * s, 162 * s
    tip = (256 + 96) * s, (300 - 150) * s
    rows = bytearray()
    for y in range(size):
        rows.append(0)  # PNG filter byte
        for x in range(size):
            col = BG
            d = math.hypot(x - cx, y - cy)
            # crown button on top
            if 232 * s <= x <= 280 * s and 64 * s <= y <= 112 * s:
                col = CYAN
            # stem connecting crown to body
            if 247 * s <= x <= 265 * s and 100 * s <= y <= 130 * s:
                col = CYAN
            # stopwatch body: cyan ring with dark face
            if d <= r_out:
                col = CYAN if d >= r_in else SURFACE
            # hand
            if d < r_in and dist_to_segment(x, y, cx, cy, tip[0], tip[1]) <= 9 * s:
                col = CYAN
            # center hub
            if math.hypot(x - cx, y - cy) <= 18 * s:
                col = CYAN
            rows.extend(col)
    return bytes(rows)


def write_png(path, size):
    raw = render(size)

    def chunk(tag, data):
        c = tag + data
        return struct.pack(">I", len(data)) + c + struct.pack(">I", zlib.crc32(c) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0)  # 8-bit RGB
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", ihdr)
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)
    print("wrote", path)


if __name__ == "__main__":
    write_png("docs/icon-192.png", 192)
    write_png("docs/icon-512.png", 512)
