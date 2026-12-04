"""
Main orchestration for the vegetable billing system.
Connects YOLO detection, scale reading, MariaDB rates, invoice storage and Tkinter UI.
Hardware must be configured and tested before real use.
"""
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from datetime import datetime

from yolo_detect_module import detect_vegetable
from calibrate_scale import init_scale
from prjui_modified import (
    launch_ui, initialize_schema, get_latest_rate, save_sale
)

BILL_FILE = Path(__file__).with_name("bill.txt")
MODEL_PATH = Path(__file__).with_name("best.pt")

def money(value):
    return Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def make_scanner(scale):
    def scan_one_item():
        # Camera detection blocks while scanning; press q in the camera window to cancel.
        name = detect_vegetable(model_path=MODEL_PATH, conf_threshold=0.80)
        if not name:
            return None

        input(f"Detected {name}. Place it on the scale and press Enter in this terminal...")
        weight_kg = Decimal(str(scale.get_stable_weight_kg())).quantize(Decimal("0.001"))
        if weight_kg <= 0:
            raise ValueError("Measured weight is zero. Check the scale and try again.")

        rate = get_latest_rate(name)
        if rate is None:
            raise LookupError(
                f"No price found for '{name}'. Use Admin: Update Price, then scan again."
            )
        amount = money(weight_kg * rate)
        return {
            "name": name,
            "weight_kg": weight_kg,
            "rate": rate,
            "amount": amount,
        }
    return scan_one_item

def finish_invoice(items):
    sale_id = save_sale(items)
    total = sum((money(i["amount"]) for i in items), Decimal("0.00"))
    lines = [
        "AI VEGETABLE BILLING SYSTEM",
        f"Invoice: {sale_id}",
        f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "-" * 52,
        f"{'Item':16} {'Weight kg':>10} {'Rate/kg':>10} {'Amount':>10}",
        "-" * 52,
    ]
    for item in items:
        lines.append(
            f"{item['name'][:16]:16} {item['weight_kg']:>10} "
            f"{item['rate']:>10.2f} {item['amount']:>10.2f}"
        )
    lines += ["-" * 52, f"TOTAL: ₹{total:.2f}", "Thank you!"]
    bill_text = "\n".join(lines)
    BILL_FILE.write_text(bill_text + "\n", encoding="utf-8")
    return sale_id, bill_text

def main():
    scale = None
    try:
        initialize_schema()
        scale = init_scale()
        print("Scale initialized. Tare the empty platform.")
        input("Remove all objects from the platform, then press Enter...")
        scale.tare()

        # Calibration is intentionally explicit: use a known certified/verified mass.
        known_text = input(
            "Enter known calibration mass in kg (e.g. 0.500), "
            "or press Enter if already calibrated and configured: "
        ).strip()
        if known_text:
            known = float(known_text)
            input("Place that known mass on the platform and press Enter...")
            scale.calibrate(known)
            input("Remove the known mass, then press Enter to continue...")

        print("Starting Tkinter UI.")
        launch_ui(make_scanner(scale), finish_invoice)
    except KeyboardInterrupt:
        print("\nStopped by user.")
    except Exception as exc:
        print(f"Startup/runtime error: {exc}")
        raise
    finally:
        if scale is not None:
            scale.close()

if __name__ == "__main__":
    main()
