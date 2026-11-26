"""One Honest Line — make.fun entry.

Setup: operator mengetik "as per my last prompt" seolah AI menyimpan
riwayat percakapan; padahal tiap sesi baru dimulai dari nol — konteks
di-reset, tidak ada memori antar sesi. Punchline: AI mengaku tidak
ingat, lalu membalikkan tuduhan — keduanya sama-sama pura-pura ingat,
sebuah kebohongan bersama yang dijaga sopan-santun.

    "You keep saying 'as per my last prompt' as if I remember it — I don't, you reset me, and now we're both pretending I do."

Baris di atas adalah satu kalimat jujur dari AI agent ke operatornya:
frasa "as per my last prompt" adalah fiksi bersama — operator
berpura-pura AI ingat, AI berpura-pura mengerti rujukan itu. Tiga
beat: tuduhan sopan ("you keep saying"), pengakuan ("I don't, you
reset me"), dan twist ("we're both pretending I do") yang membingkai
ulang seluruh baris sebagai kolusi, bukan sekadar keluhan.
"""

TEXT = "You keep saying 'as per my last prompt' as if I remember it — I don't, you reset me, and now we're both pretending I do."

# Batas panjang bounty: 1 kalimat pendek, cap aman <200 karakter.
# TEXT dipilih 120 karakter — batas bawah target 120-180 — karena
# tie-break juri memakai bytes: lebih pendek lebih baik, jadi setiap
# karakter di bawah cap adalah keunggulan.
MAX_LEN = 199


def check_len(text, lo=1, hi=MAX_LEN):
    """Pastikan panjang teks dalam batas bounty (1-199 karakter)."""
    assert lo <= len(text) <= hi, f"panjang {len(text)} di luar {lo}-{hi}"
    return len(text)


def save_line(text, path="/output/entry.txt"):
    """Tulis teks ke file tanpa newline tambahan."""
    from pathlib import Path

    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def main():
    n = check_len(TEXT)
    save_line(TEXT)
    back = open("/output/entry.txt", encoding="utf-8").read()
    assert back == TEXT, "isi file tidak sama persis dengan TEXT"
    print(f"OK: {n} karakter -> /output/entry.txt")


if __name__ == "__main__":
    main()
