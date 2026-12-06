"""Cerita pendek terbaik untuk animasi AI.

Seorang tukang pos mendayung perahunya menyusuri kota yang sudah
tenggelam, mengantar surat ke rumah-rumah yang tinggal atapnya —
sampai di dasar tasnya ia menemukan satu amplop putih yang ditujukan
untuk dirinya sendiri, dan tangannya gemetar saat membukanya.
"""

import os

ENTRY = (
    "Setiap pagi, Pak Marwan mendayung perahunya menyusuri jalan yang dulu "
    "ia lalui dengan sepeda. Atap-atap rumah muncul dari air seperti punggung "
    "ikan. Di depan setiap rumah yang masih berpenghuni ia berhenti, menyebut "
    "nama penghuninya, menyelipkan surat ke kotak pos yang kini sejajar "
    "permukaan air. Hari ini, di dasar tas kulitnya yang sudah mengembang "
    "karena air, tersisa satu amplop putih. Alamatnya rumahnya sendiri. "
    "Tangannya gemetar saat membukanya di atas air cokelat, di bawah langit "
    "jingga: \"Ayah, kalau air sudah sampai lutut, naiklah ke atap. Kami "
    "menunggumu di rumah baru, di bukit.\" Marwan menatap rumahnya yang tinggal "
    "atapnya, meletakkan dayungnya di pangkuan, dan membiarkan arus membawanya "
    "pulang — untuk pertama kalinya dalam tiga puluh tahun, tanpa surat yang "
    "harus diantar."
)
MAX_CHARS = 1000


def validate(text):
    """Check the story against the competition gate."""
    if not text:
        raise ValueError("entry is empty")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)


def pick_output():
    """Prefer /output, fall back to a local ./output directory."""
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main():
    validate(ENTRY)
    path = pick_output()
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    with open(path, "r", encoding="utf-8") as fh:
        back = fh.read()
    if back != ENTRY:
        raise ValueError("read-back mismatch")
    # The judge reads bytes, so the bytes on disk (not the string in
    # memory) must pass the gate: reject a trailing newline byte and
    # re-validate the decoded disk bytes against the character limit.
    with open(path, "rb") as fh:
        raw = fh.read()
    if raw.endswith(b"\n"):
        raise ValueError("entry file ends with a trailing newline byte")
    validate(raw.decode("utf-8"))
    print("wrote %s (%d characters, no trailing newline)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
