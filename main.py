#!/usr/bin/env python3
"""Late Again — the one-line excuse.

PROSES 3 KONSEP (ditulis sebelum satu baris kode pun):
  Konsep 1: "My smart speaker decided I needed sleep more than my job
  does, so it let me sleep in."
    -> Teknologi yang memberontak dan mengambil keputusan sendiri.
  Konsep 2: "My cat walked across my keyboard and emailed my boss a
  resignation letter, so I spent the morning un-resigning myself."
    -> Hewan peliharaan yang terlalu pintar dan menimbulkan kekacauan.
  Konsep 3: "Yesterday-me set three alarms and today-me snoozed every
  single one out of spite, so I'm here to apologize for both of us."
    -> Diri sendiri versi kemarin yang disalahkan.

YANG DICORET: Konsep 1 — paling biasa. Ini hanya klise klasik "alarm
tidak bunyi" dengan kostum smart speaker; juri sudah mendengarnya
seribu kali dalam berbagai bentuk.

YANG DIKEMBANGKAN: Konsep 3 — paling berani dan paling segar.
SUBVERSIVE TWIST: yang disalahkan bukan macet, bukan alarm, bukan
orang lain — melainkan diri sendiri dari kemarin; dan alih-alih
membela diri, pembicara justru minta maaf atas nama KEDUA versinya.
Alasan yang berbalik menjadi permintaan maaf ganda. Ini kalimat yang
benar-benar bisa diucapkan orang sungguhan sambil nyengir — lucu
dulu, masuk akal kedua.

JURI BOSAN & SKEPTIS (nilai sendiri, 1-10):
  Inovasi: 9/10 — belum ada alasan terlambat yang menyalahkan
    "yesterday-me" lalu minta maaf untuk "both of us".
  Faktor kejutan: 8/10 — belokan "out of spite" lalu "apologize for
    both of us" datang setelah setup yang terdengar biasa.
  Keduanya >= 8, jadi tidak perlu bongkar ulang.

GATE (make.fun): 1-140 karakter, satu kalimat, tanpa newline.
Teks final: 122 karakter, satu kalimat, diakhiri satu titik.
"""

import os

# Teks final — FIXED, deterministik. Stdlib saja, tanpa network,
# tanpa random, tanpa jam. Ditulis persis apa adanya ke /output/entry.txt.
ENTRY = (
    "Yesterday-me set three alarms and today-me snoozed every single "
    "one out of spite, so I'm here to apologize for both of us."
)


def main() -> None:
    """Write the single-line excuse to /output/entry.txt.

    Creates the parent directory if needed. Writes the text exactly
    as-is, with no trailing newline, so the file content is byte-for-byte
    identical to ENTRY on every run.
    """
    output_dir = "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
