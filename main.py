"""Entry untuk The Printer's Defence.

Program kecil ini menuliskan pembelaan sang printer ke berkas
entry.txt di direktori keluaran yang ditentukan lingkungan.
"""

import os
from pathlib import Path


PEMBELAAN = (
    "I wasn't jammed, I was warming up: nobody sprints a marathon "
    "five minutes after a week-long nap, not even me."
)


def direktori_keluaran() -> Path:
    """Ambil direktori tujuan dari MAKEFUN_OUTPUT_DIR, atau /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    tujuan = direktori_keluaran()
    tujuan.mkdir(parents=True, exist_ok=True)
    (tujuan / "entry.txt").write_text(PEMBELAAN, encoding="utf-8")
    assert (tujuan / "entry.txt").read_text(encoding="utf-8") == PEMBELAAN
    assert "\n" not in PEMBELAAN


if __name__ == "__main__":
    main()
