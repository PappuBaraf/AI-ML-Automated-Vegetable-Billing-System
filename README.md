# AI & ML Based Automated Standalone Vegetable Billing System

A hardware-oriented portfolio project combining computer vision, load-cell weighing and a desktop billing interface to demonstrate an automated vegetable checkout workflow.

> **Validation status:** The supplied Python modules pass a syntax compilation check. Actual Raspberry Pi camera inference, HX711 calibration, MariaDB connectivity and end-to-end billing must be validated on the target hardware before claiming production readiness.

## Prototype evidence

The project materials include genuine photographs of the Raspberry Pi-based prototype, load-cell weighing arrangement, vegetables and customer billing screen. These photographs are implementation evidence, not generated mockups or controlled benchmark results.

![Prototype setup](docs/images/prototype-wide.jpg)

![Customer billing interface and weighing setup](docs/images/prototype-closeup.jpg)

## Objective and workflow

1. Capture a vegetable image using the camera.
2. Detect its class using a trained YOLO model.
3. Measure weight using a load cell and HX711 amplifier.
4. Retrieve the matching per-kilogram rate from MariaDB.
5. Calculate item amount and invoice total.
6. Display the bill through the Tkinter interface and save transaction details.

## Technology stack

| Area | Components |
|---|---|
| Edge computer | Raspberry Pi 4 |
| Image acquisition | Raspberry Pi Camera / Picamera2 |
| Computer vision | Python, OpenCV, Ultralytics YOLO |
| Weight measurement | Load cell, HX711 ADC |
| User interface | Tkinter |
| Database | MariaDB |
| Hardware interface | Raspberry Pi GPIO and camera interface |

The supplied project presentation identifies YOLOv11, Raspberry Pi 4, Pi Camera, Load Cell, HX711, MariaDB and Tkinter as the proposed stack. Confirm exact installed versions and final device configuration against the working prototype.

## Repository contents

- `vegetable_billing_project.zip` — supplied Python source bundle and project README.
- `docs/images/` — genuine prototype photographs.

The source bundle contains:
- `yolo_detect_module.py` — camera capture and YOLO vegetable detection.
- `calibrate_scale.py` — HX711 initialization, tare and calibration helpers.
- `prjui_modified.py` — Tkinter interface and MariaDB operations.
- `prjcode_modified.py` — application orchestration and invoice generation.

## Setup overview

1. Clone the repository and extract the source archive:
   ```bash
   git clone https://github.com/PappuBaraf/AI-ML-Automated-Vegetable-Billing-System.git
   cd AI-ML-Automated-Vegetable-Billing-System
   unzip vegetable_billing_project.zip -d app
   cd app
   ```
2. Set up a Python environment compatible with Raspberry Pi OS and the selected hardware libraries.
3. Install compatible versions of `ultralytics`, `opencv-python` (or the OS-supported OpenCV package), `mariadb`, `picamera2` and an HX711 library compatible with the code.
4. Create the MariaDB database and a dedicated local database user. Keep credentials out of Git.
5. Configure connection variables:
   ```bash
   export VEG_DB_HOST=localhost
   export VEG_DB_USER=veg_user
   export VEG_DB_PASSWORD='your-local-password'
   export VEG_DB_NAME=vegetable_billing
   ```
6. Place the trained YOLO weights file at `app/best.pt`. **Model weights are not included in the supplied source archive.**
7. Ensure model class names match the vegetable names in the database price table.
8. Verify the GPIO pin assignments in `calibrate_scale.py`; tare and calibrate with a known reference mass.
9. Run:
   ```bash
   python prjcode_modified.py
   ```

## Calibration and safety

- Confirm load-cell capacity, HX711 wiring and GPIO pin mapping before use.
- Calibrate with a known mass and repeat measurements at multiple weights.
- Keep the weighing platform stable and free from vibration.
- Validate camera focus, lighting, supported classes and model confidence threshold.
- Do not use unverified measurements for commercial transactions.
- Never commit database passwords, private customer data or personal identifiers.

## Validation status

| Check | Status |
|---|---|
| Python syntax compilation of supplied modules | Passed |
| Raspberry Pi camera inference | Not independently verified here |
| HX711 calibration on physical hardware | Requires device-side validation |
| MariaDB connection and transaction flow | Requires device-side validation |
| Repeated end-to-end billing tests | Pending device-side validation |
| Trained model weights and dataset | Not included in supplied source bundle |

Publish model accuracy metrics only with the model, dataset split, evaluation method and reproducible output. No unverified performance claim is made here.

## Future improvements

- Add reproducible model training/evaluation and dataset provenance.
- Add tests for price calculation, rounding and invoice totals.
- Add hardware-in-the-loop tests for scale stability and calibration.
- Pin dependency versions and document the exact Raspberry Pi setup.
- Add sanitized sample invoices and database schema documentation.
- Add a demo video only after confirming it shows the actual running system.

## Academic context

Final-year project, Group 16, BE CSE (AI & ML), AY 2026–27. The project presentation is the source for the proposed architecture and technology stack. Student registration numbers and other personal identifiers are intentionally omitted from this public portfolio.
