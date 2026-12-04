
# AI & ML Based Automated Standalone Vegetable Billing System

A hardware-oriented engineering project combining computer vision, automated weight measurement, database integration, and a desktop billing interface to demonstrate an intelligent vegetable checkout workflow.

---

## Project Overview

The AI & ML Based Automated Standalone Vegetable Billing System is designed to automate vegetable identification, weight measurement, price retrieval, and bill generation.

The system uses a YOLO-based computer vision model to identify supported vegetables, a load cell with an HX711 amplifier to measure weight, and MariaDB to manage product prices and transaction records.

Raspberry Pi 4 acts as the central processing unit, integrating the hardware and software components. A Tkinter-based desktop interface displays the billing information.

## Prototype Evidence

The project materials include photographs of the Raspberry Pi-based prototype, load-cell weighing arrangement, vegetables, and customer billing interface.

These photographs represent implementation evidence and should not be interpreted as controlled benchmark results.

![Prototype Setup](docs/images/prototype-wide.jpg)

![Customer Billing Interface and Weighing Setup](docs/images/prototype-closeup.jpg)

---
## System Workflow

The following workflow illustrates the integration of computer vision, weight measurement, database operations, and automated billing.

```mermaid
flowchart TD
    A(["Customer Places Vegetable"])
    B["Raspberry Pi Camera"]
    C["Image Preprocessing"]
    D["YOLOv11 Detection"]
    E["Vegetable Identification"]

    F["Load Cell + HX711"]
    G["Weight Measurement"]

    H["Raspberry Pi 4 Processing"]
    I[("MariaDB Price Retrieval")]
    J["Billing Calculation<br/>Weight × Price per kg"]
    K["Tkinter GUI Display"]
    L["Invoice Generation"]
    M[("Transaction Data Storage")]
    N(["Billing Completed"])

    A --> B
    B --> C
    C --> D
    D --> E

    A --> F
    F --> G

    E --> H
    G --> H

    H --> I
    I --> J
    J --> K
    K --> L
    L --> M
    M --> N

    classDef customer fill:#E0F2FE,stroke:#0284C7,color:#0C4A6E,stroke-width:2px
    classDef vision fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A,stroke-width:2px
    classDef hardware fill:#D1FAE5,stroke:#059669,color:#064E3B,stroke-width:2px
    classDef processing fill:#FEF3C7,stroke:#D97706,color:#78350F,stroke-width:2px
    classDef database fill:#F3E8FF,stroke:#9333EA,color:#581C87,stroke-width:2px
    classDef billing fill:#FFE4E6,stroke:#E11D48,color:#881337,stroke-width:2px
    classDef completed fill:#DCFCE7,stroke:#16A34A,color:#14532D,stroke-width:2px

    class A,N customer
    class B,C,D,E vision
    class F,G hardware
    class H processing
    class I,M database
    class J,K,L billing
```
## Main Objectives

- Automate vegetable identification using computer vision.
- Measure vegetable weight using a load cell and HX711.
- Retrieve product prices from a MariaDB database.
- Calculate item prices and the final bill automatically.
- Display billing details through a Tkinter interface.
- Maintain transaction records in the database.
- Demonstrate an edge-computing solution using Raspberry Pi 4.

## Technology Stack

| Area | Technology / Component |
|---|---|
| Edge Computing | Raspberry Pi 4 |
| Image Acquisition | Raspberry Pi Camera |
| Object Detection | YOLOv11 |
| Programming Language | Python |
| Image Processing | OpenCV |
| Weight Measurement | Load Cell |
| Analog-to-Digital Conversion | HX711 |
| Desktop Interface | Tkinter |
| Database | MariaDB |
| Hardware Interface | Raspberry Pi GPIO and Camera Interface |

## Supported Vegetable Classes

The project scope includes 17 supported vegetable classes. Actual recognition depends on the classes included in the trained model and its available dataset.

## Repository Structure

```text
AI-ML-Automated-Vegetable-Billing-System/
│
├── docs/
│   └── images/
│       ├── prototype-wide.jpg
│       └── prototype-closeup.jpg
│
├── app/
│   ├── yolo_detect_module.py
│   ├── calibrate_scale.py
│   ├── prjui_modified.py
│   ├── prjcode_modified.py
│   └── best.pt
│
├── vegetable_billing_project.zip
└── README.md
```

The source archive contains the following modules:

- `yolo_detect_module.py` – Camera capture and YOLO-based vegetable detection.
- `calibrate_scale.py` – HX711 initialization, tare, and calibration helpers.
- `prjui_modified.py` – Tkinter interface and MariaDB operations.
- `prjcode_modified.py` – Application orchestration and invoice generation.

The `best.pt` model file is required for inference but is not included in the supplied source archive.

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/PappuBaraf/AI-ML-Automated-Vegetable-Billing-System.git

cd AI-ML-Automated-Vegetable-Billing-System
```

### 2. Extract the Source Code

```bash
unzip vegetable_billing_project.zip -d app

cd app
```

### 3. Configure the Python Environment

Use a Python environment compatible with Raspberry Pi OS and the selected hardware libraries.

Install the required packages using compatible versions:

```bash
pip install ultralytics
pip install opencv-python
pip install mariadb
```

Install and configure Picamera2 and an HX711 library compatible with the project code.

### 4. Configure MariaDB

Create the database and a dedicated local database user.

Set the database configuration through environment variables:

```bash
export VEG_DB_HOST=localhost
export VEG_DB_USER=veg_user
export VEG_DB_PASSWORD='your-local-password'
export VEG_DB_NAME=vegetable_billing
```

Keep database credentials private and never commit them to GitHub.

### 5. Configure the YOLO Model

Place the trained model weights file at:

```text
app/best.pt
```

Ensure that the model's class names match the vegetable names used in the MariaDB price table.

### 6. Configure the Load Cell

- Verify the HX711 wiring and GPIO pin assignments.
- Perform tare calibration.
- Calibrate using a known reference mass.
- Check measurement stability before running the billing application.

### 7. Run the Application

```bash
python prjcode_modified.py
```

---

## Hardware Requirements

| Component | Purpose |
|---|---|
| Raspberry Pi 4 | Main processing and control unit |
| Raspberry Pi Camera | Captures vegetable images |
| Load Cell | Measures vegetable weight |
| HX711 Module | Converts load-cell signals |
| Weighing Platform | Supports the vegetable during measurement |
| Display | Shows the billing interface |
| Power Supply | Provides stable power |
| Jumper Wires | Hardware connections |

## Billing Calculation

The basic item-price calculation is:

\[
\text{Item Amount} = \text{Weight (kg)} \times \text{Price per kg}
\]

The final invoice total is calculated by adding the amounts of all scanned items.

## Validation Status

The following table distinguishes source-code checks from hardware validation.

| Validation Item | Status |
|---|---|
| Python syntax compilation of supplied modules | Passed |
| Raspberry Pi camera inference | Requires device-side validation |
| YOLO model performance | Requires reproducible evaluation |
| HX711 calibration on physical hardware | Requires device-side validation |
| MariaDB connectivity | Requires device-side validation |
| Complete billing workflow | Requires end-to-end testing |
| Trained model weights and dataset | Not included in supplied source archive |

**Important:** The supplied Python modules passed a syntax compilation check. This does not establish that the complete application works on the physical Raspberry Pi. Actual camera inference, sensor calibration, database connectivity, and end-to-end billing must be tested on the target hardware before claiming successful integration.

No unverified accuracy, performance, or production-readiness claims are made.

## Calibration and Safety

- Confirm the load-cell capacity and HX711 wiring before operation.
- Calibrate using known reference weights.
- Keep the weighing platform stable and free from vibration.
- Verify camera focus and lighting conditions.
- Use an appropriate model confidence threshold.
- Do not use unverified measurements for commercial transactions.
- Never upload database passwords or private customer information.

## Future Improvements

- Expand and improve the vegetable training dataset.
- Evaluate the model using reproducible test data.
- Improve recognition under different lighting conditions.
- Add automated UPI and digital payment integration.
- Add inventory and sales analytics.
- Add cloud synchronization and reporting.
- Improve testing of billing calculations and sensor stability.

---

## Academic Context

This project is developed as part of Major Project-I (CSP701) for the BE Computer Engineering (AI & ML) program at Finolex Academy of Management and Technology, Ratnagiri, University of Mumbai.

<p align="center">
  <strong>Major Project-I | Group 16 | Academic Year 2026–2027</strong><br>
  BE Computer Engineering (AI & ML)<br>
  Finolex Academy of Management and Technology, Ratnagiri
</p>

---

## Project Team

| No. | Group Member | Role |
|---|---|---|
| 1 | Shreya Rajendra Pawaskar | Project Team Member |
| 2 | Pappu Ramesh Baraf | Project Team Member |
| 3 | Ghanshyam Tushar Belekar | Project Team Member |
| 4 | Umesh Mahesh Bhatkar | Project Team Member |

**Project Guide:** Prof. S. D. Chavan

**Department:** Computer Engineering (AI & ML)  
**Institute:** Finolex Academy of Management and Technology, Ratnagiri  
**University:** University of Mumbai  
**Project:** Major Project-I (CSP701)  
**Group Number:** 16  
**Academic Year:** 2026–2027


---

## Author

**Pappu Ramesh Baraf**  
BE Computer Engineering (AI & ML)  
GitHub: [@PappuBaraf](https://github.com/PappuBaraf)  
LinkedIn: [Pappu Baraf](https://www.linkedin.com/in/pappubarafaiml/)

---

<p align="center">
  <strong>AI & ML Based Automated Standalone Vegetable Billing System</strong><br>
  Major Project-I | Group 16 | AY 2026–2027<br>
  Finolex Academy of Management and Technology, Ratnagiri
</p>
