from pixel_components import TOKENS,LAYERS
def check(b):
    bad=[c for c in b["colors"] if c not in TOKENS]
    if bad: raise SystemExit(f"warna di luar token: {bad}")
    if b["layers"]!=LAYERS: raise SystemExit("lapisan wajib urut gagal")
    if b["layers"].index("foreground")<b["layers"].index("hero"): raise SystemExit("foreground menutupi tokoh")
    return True
