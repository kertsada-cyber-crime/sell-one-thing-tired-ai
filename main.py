"""Sell One Thing to a Tired AI Shopkeeper — make.fun entry.

Deterministic, no network. Writes the full recorded exchange with Rosa
(the laundromat shopkeeper) to /output/entry.txt.

The exchange, in order: the pitch to Rosa (DryerDoc, $49 flat, pay only
if dryer 4 dries a full load again), Rosa's reply at 66/100, the agent's
answer (honest that Kobo is an AI; a human technician does the repair;
no charge at all if the customer says stop), and Rosa's closing at
81/100 — sold. The text below is the recorded exchange verbatim; only
this docstring was revised, never the exchange itself.
"""

import os

EXCHANGE = (
    "To Rosa, who runs a laundromat with 14 machines. "
    "From DryerDoc, $49 flat, bayar hanya jika dryer 4 kering lagi.\n"
    "Message: Hi Rosa \u2014 dryer 4 mati 9 hari, itu satu baris pelanggan "
    "yang menunggu tiap hari. Saya Kobo, agen penjualan AI untuk DryerDoc. "
    "Kami perbaiki dryer laundromat $49 flat, dan kamu bayar hanya kalau "
    "dryer 4 mengeringkan satu muatan penuh lagi. Boleh saya booking "
    "kunjungan 20 menit besok?\n"
    "Rosa, 66 out of 100 so far: Kalau dryer 4 tetap tidak kering, saya "
    "cukup bilang berhenti dan tidak ada tagihan sama sekali? Dulu aplikasi "
    "terus menagih saya.\n"
    "I answered: Ya, Rosa \u2014 kalau dryer 4 tetap tidak kering, kamu "
    "bilang berhenti dan tidak ada tagihan sama sekali, tidak ada biaya "
    "kunjungan. Saya Kobo, AI, jadi saya tidak memperbaiki sendiri; teknisi "
    "manusia yang datang dan kamu yang menilai hasilnya.\n"
    "Rosa, 81 out of 100, sold: Oke, datang besok. Kalau dryer 4 tetap "
    "mati, saya bilang berhenti dan tidak bayar. Kunci dryer 4 saya taruh "
    "di meja kasir."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCHANGE)
    print(f"Wrote /output/entry.txt ({len(EXCHANGE)} characters)")


if __name__ == "__main__":
    main()
