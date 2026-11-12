# Adaptive EKF Flight Controller for UAVs: State Estimation, PCB Design and Thermal/EMI Validation
The project develops a data-driven environmental noise model using real-world weather statistics and demonstrates how adaptive covariance estimation improves state estimation accuracy compared to conventional filtering techniques.

---

# Project Overview

Modern UAVs rely heavily on onboard sensors such as IMUs and barometric pressure sensors for navigation and control. Unfortunately, these sensors are affected by

- Gaussian sensor noise
- Wind-induced oscillations
- Sudden disturbances (gusts)
- Thermal drift
- Time-varying environmental conditions

Traditional Kalman Filters assume constant measurement noise and therefore degrade in performance when operating under dynamic environments.

This project implements an **Adaptive Extended Kalman Filter (AEKF)** that continuously updates its measurement covariance matrix using innovation statistics, enabling robust estimation under non-stationary noise.

---

## Table of contents

- [Project Overview](#project-overview)
- [System Architecture](#system-architecture)
- [Features](#features)
- [Repository Structure](#repository-structure)
- [UAV CAD Model](#uav-cad-model)
- [Composite Noise Model](#composite-noise-model)
- [Adaptive Extended Kalman Filter](#adaptive-extended-kalman-filter)
- [Simulink Model](#simulink-model)
- [Results](#results)
  - [Sensor Data Filtering - Flowchart](#sensor-data-filtering---flowchart)
  - [Simulink & Hardware Validation](#simulink--hardware-validation)
- [Software Used](#software-used)
- [Future Work](#future-work)
- [Flight Controller Hardware](#flight-controller-hardware)
  - [Hardware Specifications](#hardware-specifications)
  - [Schematic Design](#schematic-design)
  - [Design Considerations](#design-considerations)
  - [PCB Layout](#pcb-layout)
  - [3D Renders](#3d-renders)
  - [Bill of Materials](#bill-of-materials)
  - [Fabrication Outputs](#fabrication-outputs)
- [Thermal Analysis (Ansys Icepak)](#thermal-analysis-ansys-icepak)
- [EMI and EMC Analysis](#emi-and-emc-analysis)
- [Hardware Design Recommendations](#hardware-design-recommendations)
- [Hardware Conclusions](#hardware-conclusions)
- [License](#license)

--- 

# System Architecture

<img width="502" height="188" alt="image" src="https://github.com/user-attachments/assets/0fec11b9-6e2a-40bd-8e4f-dd4724f7d24b" />

---

# Features

✔ Data-driven environmental noise modelling

✔ Adaptive Extended Kalman Filter implementation

✔ Innovation-based covariance adaptation

✔ MATLAB/Simulink simulation

✔ UAV-oriented state estimation framework

✔ Parameter tuning through simulation

✔ Modular architecture suitable for future embedded implementation

✔ Custom 4-layer ESP32-S3 flight controller PCB (KiCad 9, DRC/ERC clean)

✔ Steady-state CFD thermal analysis of the PCB (Ansys Icepak)

✔ Radiated-emission EMI pre-compliance (layout-based calculation + Ansys HFSS)

---

# Repository Structure

```
AEKF-UAV-State-Estimation/
│
├── Simulink_Model/
├── Dataset/
│   ├── Weather_Data.csv
│   └── Sensor_data.csv
├── Google_Colab/
│   └── Noise_Modelling.ipynb
├── Paper/
│   └── IEEE_Paper.pdf
├── PCB_Design/
│   ├── KiCad_Project/            # .kicad_sch, .kicad_pcb, .kicad_pro, netlist, ERC/DRC reports
│   ├── Schematic/                # Schematic PDF, SVG and PNG
│   ├── Layout/                   # Per-layer layout plots (SVG + PNG)
│   ├── 3D_Renders/               # Top, bottom and isometric renders
│   ├── BOM/                      # KiCad BOM + BOM with component functions
│   └── Fabrication/
│       ├── Gerbers/              # Gerbers, Excellon drill, job file (JLCPCB)
│       ├── Assembly/             # Pick-and-place (CPL)
│       └── Exchange/             # STEP 3D model, IPC-2581, IDF
├── Thermal_EMI_Analysis/
│   ├── Thermal/
│   │   ├── Images/               # Icepak temperature plots, summary chart
│   │   └── Data/                 # Per-component temperature CSVs (3 cases)
│   ├── EMI/
│   │   ├── Images/               # Emission estimates, HFSS S11 and emission vs limit
│   │   └── Data/                 # Pre-compliance summary, HFSS far-field CSVs
│   ├── Ansys_Project/            # Ansys Electronics Desktop project (Icepak + HFSS designs)
│   ├── Scripts/                  # Layout extraction, EMI calculation, HFSS IronPython scripts
│   └── Report/                   # Full thermal + EMI report (HTML)
└── README.md
```

---

# UAV CAD Model

<p align="center">

<img width="502" height="467" alt="image" src="https://github.com/user-attachments/assets/c74482aa-57a2-4100-97bf-8019a2834c52" />

</p>

# Composite Noise Model 

The simulated sensor noise is composed of four different components.

- Gaussian Noise
- Oscillatory Turbulence
- Random Gust Spikes
- Thermal Drift

The overall measurement becomes

Vk = V_gauss + V_osc + V_spike + bk

where

- Gaussian component models wind uncertainty
- Oscillatory component models turbulence
- Spike component models sudden gusts
- Drift models temperature-induced sensor bias

---

## Composite Noise Model Visualization

<p align="center">

<img width="502" height="329" alt="image" src="https://github.com/user-attachments/assets/b9412216-3404-45e4-b938-0afb3396be3b" />

</p>

---

# Adaptive Extended Kalman Filter

Unlike a conventional EKF, the proposed filter updates the measurement covariance online.

The filter performs

1. Prediction

2. Innovation

3. Kalman Gain Computation

4. State Update

5. Covariance Update

6. Adaptive Measurement Covariance Update

The adaptive covariance equation is

R_k = alpha*R_k-1 + (1-alpha)y_k^2

where

- (R_k) is the measurement covariance
- (y_k) is the innovation
- (alpha) is the forgetting factor

---

# Simulink Model

The complete system was modeled and validated in MATLAB Simulink.

The simulation contains

- Sensor model
- Noise generation
- Adaptive EKF
- Controller
- Scope blocks

---

### Simulink Block Diagram

<p align="center">

<img width="560" height="209" alt="image" src="https://github.com/user-attachments/assets/f4d8a2c7-ac18-4da1-8bf6-c6bfcd019fba" />

</p>

---

# Results

The AEKF demonstrates

- Significant reduction in sensor noise
- Better signal smoothness
- Stable state estimation
- Improved controller response
- Adaptation to varying environmental conditions

---

## Sensor Data Filtering - flowchart

<p align="center">

<img width="502" height="831" alt="image" src="https://github.com/user-attachments/assets/18f2f4b6-74cf-4c9d-b957-a8ea507ba558" />

</p>

---

## Simulink & Hardware Validation

<p align="center">
          
<img width="502" height="394" alt="image" src="https://github.com/user-attachments/assets/35f5ba84-130d-44b5-a308-a3fcf2d87dd8" />

</p>

<p align="center">

<img width="502" height="377" alt="image" src="https://github.com/user-attachments/assets/a55cd8dc-550e-4368-bf87-a553177bc703" />

</p>

<p align="center">
          
<img width="417" height="222" alt="image" src="https://github.com/user-attachments/assets/dc13cab4-cc15-45c6-9629-114155f138ad" />

<img width="426" height="214" alt="image" src="https://github.com/user-attachments/assets/48b69bb0-435c-47d1-b934-ad53c7188429" />

</p>

---

# Software Used

| Software | Purpose |
|-----------|---------|
| MATLAB | Numerical Computing |
| Simulink | System Simulation |
| Google Colab | Dataset Analysis |
| SolidWorks | UAV Design |
| Kaggle Dataset | Weather Statistics |
| KiCad 9.0 | Schematic capture, 4-layer PCB layout, DRC/ERC, Gerbers, 3D renders |
| Ansys Icepak (Electronics Desktop 2025 R2) | Conjugate CFD thermal analysis of the PCB |
| Ansys HFSS (Electronics Desktop 2025 R2) | Full-wave radiated-emission simulation of the worst EMI source |
| Ansys Mechanical (Workbench 2026 R1) | Preliminary conduction-only thermal check |
| Python (NumPy, Matplotlib) | Layout geometry extraction, emission spectra, post-processing |

---

# Future Work

- Embedded implementation on STM32
- PX4 / ArduPilot integration
- Multi-sensor fusion
- GPS integration
- Magnetometer integration
- Quaternion-based EKF
- Flight controller validation
- Hardware-in-the-loop (HIL) simulation

---

# Flight Controller Hardware

A dedicated flight controller board was designed to run the AEKF on real hardware. It carries the same sensor set used in the filter (MPU-6050 IMU and BMP280 barometer), an ESP32-S3 for estimation and control, four on-board brushed-motor drivers, external ESC outputs, and a 2S 18650 power system. The board was designed in KiCad 9 for JLCPCB 4-layer fabrication and then validated thermally and for electromagnetic emissions in Ansys.

<p align="center">
<img width="620" alt="Flight controller PCB, isometric 3D render" src="PCB_Design/3D_Renders/PCB_3D_Isometric.png" />
</p>

## Hardware Specifications

| Parameter | Value |
|---|---|
| MCU | ESP32-S3-WROOM-1 (dual-core 240 MHz, native USB, Wi-Fi + BLE) |
| Sensors | MPU-6050 6-axis IMU (I²C, data-ready interrupt), BMP280 barometer (I²C) |
| Motor drive | 4 × DRV8212P H-bridges for N20 brushed motors (independent IN1/IN2 PWM, shared nSLEEP) |
| ESC outputs | 4 × PWM / DShot600 signals on a 5-pin header (J6) for brushless ESCs |
| Power input | 2S Li-ion (2 × 18650, 7.4 V nominal, 8.4 V full) or USB-C 5 V |
| Logic supply | AP63203 3.3 V synchronous buck, 1.1 MHz, up to 2 A |
| Protection | 15 A fuse, SMAJ9.0CA TVS, dual P-MOSFET reverse-polarity + soft switch, USBLC6 ESD on USB |
| Expansion | I²C header (J7), UART header (J8), USB-C (programming / debug) |
| Board | 100 × 100 mm, 1.6 mm, 4 layers, corner motor cut-outs, 4 mounting holes |
| Stackup | JLC04161H-7628: F.Cu / 0.1 mm prepreg / In1 / 1.24 mm core / In2 / 0.1 mm prepreg / B.Cu |
| Size of design | 69 components (37 BOM lines), 52 nets, 578 track segments (≈ 1.93 m), 99 vias |
| Verification | ERC: 0 violations · DRC: 0 errors, 0 unconnected pads (see [notes](#pcb-layout)) |

## Schematic Design

<p align="center">
<img width="900" alt="Flight controller schematic" src="PCB_Design/Schematic/UAV_Flight_Controller_Schematic.png" />
</p>

Full-resolution schematic: [PDF](PCB_Design/Schematic/UAV_Flight_Controller_Schematic.pdf) · [SVG](PCB_Design/Schematic/UAV_Flight_Controller.svg)

The schematic is organised in functional blocks. Every connection is made with net labels and power symbols placed directly on pins, which keeps each block self-contained.

| Block | Parts | Description |
|---|---|---|
| Battery and protection | BT1, BT2, F1, Q1, Q2, SW1, R1, D3, C27 | Two 18650 cells in series; 15 A fuse; back-to-back AON6411 P-MOSFETs give reverse-polarity protection and let the small slide switch SW1 control the full motor current through the gate; SMAJ9.0CA TVS clamps transients; 470 µF bulk capacitor for motor surges |
| Battery monitor | R2, R3, C1 | 100 k / 33 k divider: 8.4 V → 2.08 V at the ESP32 ADC (`BATT_SENSE`), filtered by 100 nF |
| Power OR-ing | D1, D2 | SS34 Schottky diodes select the higher of battery and USB VBUS for the buck input, so the board runs from USB on the bench without a battery |
| 3.3 V regulator | U6, L1, C2–C5 | AP63203 buck, 3.9 µH inductor, 10 µF in / 2 × 22 µF out, 100 nF bootstrap |
| USB-C | J1, R4, R5, U7 | USB 2.0 device; 5.1 k CC pull-downs advertise a sink; USBLC6-2SC6 ESD protection on D+/D− into the ESP32-S3 native USB |
| MCU | U1, SW2, SW3, R6, R7, C6–C8 | ESP32-S3-WROOM-1 with EN RC reset (10 k / 1 µF), BOOT button, decoupling |
| Sensors | U8, U9, R10–R12, C9–C14 | MPU-6050 (interrupt to `IMU_INT`) and BMP280 on a shared I²C bus with 4.7 k pull-ups |
| Motor drivers | U2–U5, C15–C26, J2–J5, R8 | One DRV8212P per motor with 100 nF + 10 µF on VM and 100 nF on VCC; `MOT_nSLEEP` held low by 100 k until firmware enables the drivers |
| ESC / expansion | J6, J7, J8 | 4 ESC signal lines (GPIO 38–41), I²C and UART expansion |
| Status | D4, R9 | Status LED |

## Design Considerations

**Power and protection**
- The motor rail (`+BATT`) and the logic rail (`+3V3`) are separated: motors draw directly from the battery through the fuse and MOSFET switch, while the ESP32 and sensors are fed by the buck regulator. Motor current spikes therefore do not reach the sensors.
- The power switch drives the MOSFET gates instead of carrying motor current, so a small SMD slide switch is sufficient.
- Battery voltage is measured for low-voltage cut-off and for the AEKF process model (thrust scales with supply voltage).

**Motors and propulsion**
- The DRV8212P is a 2 × 2 mm H-bridge with low R<sub>DS(on)</sub>; each one sits next to its motor header so the high-current loop is only ~4 mm long.
- The four N20 brushed motors are suitable for bench testing and ground validation of the control loop. For free flight with real thrust, the J6 header provides four PWM / DShot600 outputs for external brushless ESCs, which is the intended flight configuration.

**Sensors and signal integrity**
- The IMU is placed near the board centre, away from the motor drivers, the buck converter and the board edges, to reduce vibration and magnetic and thermal coupling into the measurements the AEKF depends on.
- The barometer is kept away from the buck converter and the ESP32 module (heat sources) because temperature drift appears directly as an altitude error, the same drift term modelled in the composite noise model above.
- The ESP32-S3 antenna overhangs a copper keep-out zone at the board edge; no copper is poured under or in front of it.
- USB D+/D− are routed as a pair from the connector through the ESD device to the MCU over a continuous ground plane.

**Stackup and layout rules**
- F.Cu: signals + GND pour · In1: solid GND plane · In2: +3V3 plane · B.Cu: +BATT pour + signal crossings.
- Netclasses: Default 0.2 mm track / 0.15 mm clearance / 0.6–0.3 mm vias; Power 0.3 mm (up to 2.0 mm on battery paths) / 0.2 mm clearance / 0.8–0.4 mm vias; 0.45–0.2 mm vias for the USB-C connector escapes. All within JLCPCB 4-layer capabilities (min. 0.127 mm track and clearance).
- The DRV8212P footprints use thermal vias in the exposed pad to spread heat into the inner planes; the ground pour uses solid connections for SMD pads and thermal reliefs only for through-hole pads.
- Large square cut-outs in the four corners leave room for the motors and props.

## PCB Layout

| Top copper (F.Cu) | Bottom copper (B.Cu, mirrored) |
|:---:|:---:|
| <img width="420" alt="Top copper layer" src="PCB_Design/Layout/Layout_Top_Copper.png" /> | <img width="420" alt="Bottom copper layer" src="PCB_Design/Layout/Layout_Bottom_Copper.png" /> |
| **Inner 1: GND plane (In1.Cu)** | **Inner 2: +3V3 plane (In2.Cu)** |
| <img width="420" alt="Inner layer 1 GND plane" src="PCB_Design/Layout/Layout_Inner1_GND.png" /> | <img width="420" alt="Inner layer 2 3V3 plane" src="PCB_Design/Layout/Layout_Inner2_3V3.png" /> |
| **All copper layers** | **Top assembly (silkscreen, fab, courtyards)** |
| <img width="420" alt="All copper layers" src="PCB_Design/Layout/Layout_All_Copper.png" /> | <img width="420" alt="Top assembly drawing" src="PCB_Design/Layout/Layout_Assembly_Top.png" /> |

Vector versions of every layer are in [`PCB_Design/Layout/`](PCB_Design/Layout/).

**Verification status**
- **ERC:** 0 violations ([report](PCB_Design/KiCad_Project/ERC.rpt)).
- **DRC:** 0 errors and 0 unconnected pads. Seven violations are excluded on purpose: four USB-C ground pads that sit 0.185 mm from the connector's plastic peg holes (part of the manufacturer footprint), and three cosmetic silkscreen-on-mask clips. The command-line DRC also reports one *library mismatch* warning for U1 because the ESP32 footprint was edited locally; it has no electrical effect ([report](PCB_Design/KiCad_Project/DRC.rpt)).
- Schematic and PCB are in sync (0 parity differences).

## 3D Renders

| Top | Bottom |
|:---:|:---:|
| <img width="430" alt="3D render, top" src="PCB_Design/3D_Renders/PCB_3D_Top.png" /> | <img width="430" alt="3D render, bottom" src="PCB_Design/3D_Renders/PCB_3D_Bottom.png" /> |

The 3D model is also exported as [STEP](PCB_Design/Fabrication/Exchange/UAV_Flight_Controller.step) for the SolidWorks UAV assembly and for the Ansys thermal model.

## Bill of Materials

| Designator | Qty | Value | Package | Function |
|---|:---:|---|---|---|
| U1 | 1 | ESP32-S3-WROOM-1 | RF module | Flight MCU: AEKF, motor/ESC control, USB, Wi-Fi/BLE telemetry |
| U8 | 1 | MPU-6050 | QFN-24 4×4 | 6-axis IMU |
| U9 | 1 | BMP280 | LGA-8 2×2.5 | Barometric altitude |
| U2–U5 | 4 | DRV8212P | WSON-8 2×2 + thermal vias | H-bridge per N20 motor |
| U6 | 1 | AP63203WU | TSOT-23-6 | 3.3 V buck regulator, 1.1 MHz |
| U7 | 1 | USBLC6-2SC6 | SOT-23-6 | USB ESD protection |
| Q1, Q2 | 2 | AON6411 | DFN 5×6 | Reverse-polarity protection / power switch |
| F1 | 1 | 15 A | 2512 | Battery fuse |
| D3 | 1 | SMAJ9.0CA | SMA | TVS on battery rail |
| D1, D2 | 2 | SS34 | SMA | Battery / USB OR-ing |
| L1 | 1 | 3.9 µH | NR-40xx | Buck inductor |
| C27 | 1 | 470 µF | Electrolytic 10×10 | Motor bulk capacitor |
| C4, C5 | 2 | 22 µF | 0805 | Buck output |
| C2, C7, C16, C19, C22, C25 | 6 | 10 µF | 0805 | Buck input / driver bulk |
| C1, C3, C8, C9, C11, C13–C15, C17, C18, C20, C21, C23, C24, C26 | 15 | 100 nF | 0603 | Decoupling, bootstrap, filtering |
| C6 / C10 / C12 | 3 | 1 µF / 2.2 nF / 10 nF | 0603 | EN delay / IMU charge pump / IMU regulator |
| R1, R2, R8 · R3 | 3 · 1 | 100 k · 33 k | 0603 | Gate pull, battery divider, nSLEEP pull-down |
| R4, R5 | 2 | 5.1 k | 0603 | USB-C CC sink |
| R6, R7, R12 | 3 | 10 k | 0603 | EN / BOOT pull-ups, BMP280 SDO |
| R10, R11 | 2 | 4.7 k | 0603 | I²C pull-ups |
| R9, D4 | 2 | 1 k, LED | 0603 | Status LED |
| SW1 · SW2, SW3 | 1 · 2 | Power · Reset/Boot | PCM12 · TL3342 | Power switch, ESP32 buttons |
| J1 | 1 | USB-C | HC-TYPE-C-16P | USB 2.0 + 5 V input |
| J2–J5 | 4 | Motor 1–4 | 1×02 2.54 mm | N20 motors |
| J6 · J7 · J8 | 1 · 1 · 1 | ESC · I²C · UART | 1×05 · 1×04 · 1×03 2.54 mm | Expansion headers |
| BT1, BT2 | 2 | 18650 holder | MPD BH-18650-PC2 | 2S battery |

Machine-readable versions: [KiCad BOM](PCB_Design/BOM/UAV_Flight_Controller_BOM.csv) · [BOM with functions](PCB_Design/BOM/UAV_Flight_Controller_BOM_with_functions.csv)

## Fabrication Outputs

| Output | Location |
|---|---|
| Gerber RS-274X (F/B Cu, In1, In2, masks, paste, silkscreen, edge cuts) + job file | [`PCB_Design/Fabrication/Gerbers/`](PCB_Design/Fabrication/Gerbers/) |
| Excellon drill file | `PCB_Design/Fabrication/Gerbers/UAV_Flight_Controller.drl` |
| Pick-and-place (CPL) | [`PCB_Design/Fabrication/Assembly/UAV_Flight_Controller_CPL.csv`](PCB_Design/Fabrication/Assembly/UAV_Flight_Controller_CPL.csv) |
| STEP 3D model, IPC-2581, IDF (.emn/.emp) | [`PCB_Design/Fabrication/Exchange/`](PCB_Design/Fabrication/Exchange/) |
| KiCad source + netlist | [`PCB_Design/KiCad_Project/`](PCB_Design/KiCad_Project/) |

---

# Thermal Analysis (Ansys Icepak)

## Method

A steady-state conjugate heat-transfer analysis was run in **Ansys Icepak** (Electronics Desktop 2025 R2): conduction in the board and packages, buoyancy-driven or forced air flow around the board, and surface-to-surface radiation (Discrete Ordinates). The board and every heat-dissipating package were modelled at their real KiCad positions and sizes.

A first conduction-only pass in Ansys Mechanical (from the STEP model, uniform film coefficient) gave driver peaks of 92–105 °C. It was replaced by the Icepak model because it could not represent air flow or the drivers' exposed-pad heat path, and the Student mesh limit forced removal of most small parts.

**Heat sources**

| Component | Power | Basis |
|---|---|---|
| DRV8212P (each of 4) | 0.3 W normal, 0.8 W stall | P = I² · R<sub>DS(on),HS+LS</sub> ≈ (1 A)² × 0.3 Ω; stall ≈ 1.6 A |
| AP63203 buck | 0.15 W | ~0.35 A output at ~85 % efficiency |
| ESP32-S3 module | 0.6 W | ~180 mA at 3.3 V with Wi-Fi active |

**Effective board conductivity.** Copper coverage was measured from the KiCad zone fills and tracks: F.Cu 84.0 %, In1 89.4 %, In2 89.1 %, B.Cu 83.3 %. Layers conduct in parallel in-plane and in series through the thickness:

$$k_{xy}=\frac{\sum_i t_i\,\varphi_i\,k_{Cu}+t_{FR4}\,k_{FR4}}{t}=\frac{0.035\,(0.840+0.894+0.891+0.833)\cdot 385+1.46\cdot 0.30}{1.6}\approx 29.4\ \mathrm{W/m\,K}$$

$$k_{z}=\frac{t}{\sum_i t_i/k_i}\approx\frac{1.6}{1.46/0.30+0.14/385}\approx 0.33\ \mathrm{W/m\,K}$$

A conservative, isotropic **21.8 W/m·K** (≈ 26 % below the ideal continuous-copper value, for clearances, splits and thermal reliefs) was used. The isotropic value also stands in for the exposed-pad thermal vias, which carry heat from each driver into the inner planes.

**Model set-up**

| Item | Setting |
|---|---|
| Packages | DRV8212P 2 × 2 × 0.8 mm (k = 5.7 W/m·K); AP63203 2.8 × 2.9 × 1.0 mm and ESP32 module 18 × 25.5 × 3.1 mm (k = 4 W/m·K) |
| Air domain | ±50 % in X/Y, 100 mm above and 50 mm below the board; gravity −Z |
| Flow / radiation | Laminar, Discrete Ordinates radiation |
| Mesh | Max element 4 × 4 × 3 mm, min gap 0.4 / 0.4 / 0.2 mm, 2-level multi-level meshing: **329,263 cells** |
| Case 1 | Still air (natural convection), 30 °C ambient, 0.3 W per driver: normal flight |
| Case 2 | Still air, 40 °C ambient, 0.8 W per driver: worst case (motor stall, hot day) |
| Case 3 | 3 m/s downward velocity inlet (propeller wash), 30 °C, 0.3 W per driver |

## Results

| Component (max temperature) | Case 1: still air, 30 °C | Case 2: stall, 40 °C | Case 3: 3 m/s wash, 30 °C |
|---|:---:|:---:|:---:|
| U2 DRV8212P (M1) | 53.7 °C | 92.4 °C | 45.1 °C |
| U3 DRV8212P (M2) | 51.4 °C | 90.6 °C | 44.1 °C |
| U4 DRV8212P (M3) | **53.8 °C** | **92.6 °C** | **45.1 °C** |
| U5 DRV8212P (M4) | 52.3 °C | 91.4 °C | 44.6 °C |
| U6 AP63203 buck | 44.3 °C | 62.0 °C | 36.9 °C |
| U1 ESP32-S3 module | 44.6 °C | 62.4 °C | 35.7 °C |
| PCB min / mean / max | 38.1 / 40.4 / 51.6 °C | 54.4 / 58.4 / 86.6 °C | 31.3 / 32.8 / 42.9 °C |
| Margin to DRV8212P thermal shutdown (150 °C) | 96 K | 57 K | 105 K |

<p align="center">
<img width="760" alt="Icepak results per component for the three cases" src="Thermal_EMI_Analysis/Thermal/Images/thermal_summary_bar_chart.png" />
</p>

| Case 1: normal flight, still air | Case 2: stall at 40 °C | Case 3: propeller wash 3 m/s |
|:---:|:---:|:---:|
| <img width="300" alt="Case 1 isometric" src="Thermal_EMI_Analysis/Thermal/Images/case1_nominal30C_isometric.png" /> | <img width="300" alt="Case 2 isometric" src="Thermal_EMI_Analysis/Thermal/Images/case2_stall40C_isometric.png" /> | <img width="300" alt="Case 3 isometric" src="Thermal_EMI_Analysis/Thermal/Images/case3_airflow3ms_isometric.png" /> |
| <img width="300" alt="Case 1 top view" src="Thermal_EMI_Analysis/Thermal/Images/case1_nominal30C_top.png" /> | <img width="300" alt="Case 2 top view" src="Thermal_EMI_Analysis/Thermal/Images/case2_stall40C_top.png" /> | <img width="300" alt="Case 3 top view" src="Thermal_EMI_Analysis/Thermal/Images/case3_airflow3ms_top.png" /> |
| <img width="300" alt="Case 1 vertical section through U2 and U4" src="Thermal_EMI_Analysis/Thermal/Images/case1_nominal30C_side_section_y9mm.png" /> | <img width="300" alt="Case 2 vertical section through U2 and U4" src="Thermal_EMI_Analysis/Thermal/Images/case2_stall40C_side_section_y9mm.png" /> | <img width="300" alt="Case 3 side view" src="Thermal_EMI_Analysis/Thermal/Images/case3_airflow3ms_side_view.png" /> |

*Top row: isometric surface temperature. Middle row: top view. Bottom row: vertical section through U2/U4 (cases 1–2) showing the rising warm-air plume, and the side view of case 3 where the downwash holds the warm layer against the board.*

**Derived figures**
- Junction temperature: T<sub>J</sub> ≈ T<sub>case</sub> + P · ψ<sub>JT</sub>; with ψ<sub>JT</sub> of a few °C/W for a 2 × 2 mm WSON, T<sub>J</sub> is within ~1–4 °C of the values above, even at 0.8 W.
- Board-to-ambient thermal resistance from case 1 (mean rise 10.4 K at 1.95 W total): **≈ 5.3 K/W** in still air; **≈ 1.4 K/W** with 3 m/s propeller wash.

**Thermal conclusions**
- All parts stay well inside their ratings in normal flight, with or without airflow.
- The motor drivers are the hottest parts. Their temperature is set mainly by the path from the 2 × 2 mm pad into the copper planes, which is why airflow lowers them by only ~9 K.
- At stall and 40 °C the drivers reach ~93 °C, still 57 K below thermal shutdown. Firmware should still limit stall duration (current sensing or a stall timeout).
- The ESP32 and the barometer area stay near 45 °C in still air, which keeps sensor thermal drift low.

---

# EMI and EMC Analysis

## Scope and limits

Radiated emissions from 30 MHz to 1 GHz were compared with **CISPR 32 Class B at 3 m** (quasi-peak): **40 dBµV/m** below 230 MHz and **47 dBµV/m** from 230 MHz to 1 GHz (FCC Part 15 Class B at 3 m is similar: 40 / 43.5 / 46 dBµV/m). Conducted emissions are not covered because the board is battery powered. The ESP32-S3-WROOM-1 radio is a pre-certified module and is outside this scope.

The analysis has two stages: an emission estimate for every noise source using geometry extracted from the KiCad layout, followed by a full-wave Ansys HFSS simulation of the worst source.

## Layout facts extracted from KiCad

| Item | From the layout | EMI relevance |
|---|---|---|
| Buck switching loop | C2 → U6 VIN → U6 GND via top pour, ≈ 7 × 1.5 mm | Loop area ≈ 10 mm² |
| Motor-driver supply loops | 100 nF capacitor → DRV pin 1 → exposed pad, ≈ 3.3 × 1.6 mm | ≈ 5 mm² each |
| Motor outputs | 3.7–4.3 mm traces to J2–J5 | Short; the motor leads dominate |
| USB D+/D− | 25 mm on F.Cu, 0.1 mm above the In1 GND plane | Small loops (25 × 0.135 mm) |
| ESC1–ESC4 | 76–81 mm on B.Cu to J6, then onto external cables | Longest fast-edge nets that leave the board |
| GND plane ties | 1 standalone GND via + 28 through-hole GND pads | Largest gap 34 mm; buck and 3.3 V capacitors 16–19 mm from a tie |
| In1/In2 plane cavity | 100 × 100 mm, 1.24 mm apart, ε<sub>r</sub> 4.5 | 305 pF; resonances at 707 MHz and 1.0 GHz |

## Calculation method

Each source is a trapezoidal waveform (amplitude *A*, period *T*, duty *D*, rise time *t<sub>r</sub>*). The upper bound of its harmonic spectrum is

$$|c_n|\le 2AD\cdot\min\!\left(1,\frac{1}{\pi nD}\right)\cdot\min\!\left(1,\frac{1}{\pi n\,t_r/T}\right),\qquad n=f\,T$$

Differential-mode loop radiation over a ground plane, and common-mode radiation from a cable of length *L*, at distance *r* = 3 m:

$$E_{DM}=2.63\times10^{-14}\,\frac{f^{2}A_{loop}I}{r}\qquad E_{CM}=2\times1.257\times10^{-6}\,\frac{f\,L\,I_{CM}}{r},\qquad I_{CM}=2\pi f\,C_{stray}\,V(f)$$

The receiver is modelled as a peak detector with 120 kHz resolution bandwidth. When the repetition rate is below the bandwidth, harmonics add within one bandwidth (impulse bandwidth 1.5 × RBW). The estimate is therefore conservative against the quasi-peak limit.

| Source | Model | Amplitude | f<sub>0</sub> | D | t<sub>r</sub> | Geometry |
|---|---|---|---|---|---|---|
| Buck AP63203 switching loop | DM | 0.30 A | 1.1 MHz | 0.45 | 5 ns | A = 10 mm² |
| 4 × DRV8212P supply loops | DM, coherent | 1.0 A | 20 kHz | 0.5 | 100 ns | A = 5 mm² each |
| 4 × motor leads | CM, coherent | 7.4 V | 20 kHz | 0.5 | 100 ns | C = 5 pF, L = 80 mm |
| 4 × ESC signal cables | CM, coherent | 3.3 V | 600 kHz (DShot600) | 0.5 | 3 ns | C = 3 pF, L = 150 mm |
| USB full-speed traces | DM | 37 mA | 6 MHz | 0.5 | 4 ns | A = 25 × 0.135 mm |
| USB cable (bench only) | CM, 1 % imbalance | 0.37 mA | 6 MHz | 0.5 | 4 ns | L = 1 m |

Worked example (ESC cables at 110 MHz): *n* = 183, *V(f)* ≈ 11 mV, *I<sub>CM</sub>* = 2π · 110 MHz · 3 pF · 11 mV ≈ 23 µA, *E* ≈ 0.32 mV/m = 50 dBµV/m per cable → 62 dBµV/m for four coherent channels.

## Calculated results

| Source | Worst frequency | Estimate (dBµV/m) | Limit | Margin | Result |
|---|:---:|:---:|:---:|:---:|:---:|
| 4 × ESC signal cables | 110 MHz | 62.1 | 40 | −22.1 dB | ❌ |
| USB cable 1 m (bench only) | 30 MHz | 61.5 | 40 | −21.5 dB | ❌ |
| 4 × motor leads | 30 MHz | 27.2 | 40 | +12.8 dB | ✅ |
| Buck switching loop | 64 MHz | 1.4 | 40 | +38.6 dB | ✅ |
| USB D+/D− traces | 80 MHz | −9.6 | 40 | +49.6 dB | ✅ |
| 4 × DRV8212P supply loops | 32 MHz | −23.9 | 40 | +63.9 dB | ✅ |

<p align="center">
<img width="760" alt="Calculated emission envelopes against CISPR 32 Class B" src="Thermal_EMI_Analysis/EMI/Images/EMI_radiated_estimate.png" />
</p>

Every circuit on the board passes with a large margin. The two failures are both cables that leave the board, so the worst one was checked with a full-wave simulation.

## HFSS simulation of the worst source (ESC trace + cable)

| Item | Setting |
|---|---|
| Geometry | 100 × 100 mm ground plane with 0.1 mm FR4; ESC1 trace 0.2 mm wide (38.35 + 8.93 mm) from the ESP32 pin to J6; J6 pins; 150 mm two-wire lead (signal + GND, 0.3 mm conductors, 2.39 mm apart), 1 mm above the board, open at the far end |
| Excitation | 50 Ω lumped port between trace and plane at the ESP32 end |
| Boundary / solver | Auto-open radiation region; adaptive mesh at 1 GHz (ΔS = 0.02); discrete sweep 30–1000 MHz in 10 MHz steps (98 points) with saved fields; infinite-sphere far field |
| Post-processing | HFSS gives the peak radiation intensity *MaxU* per 1 W incident. For each harmonic *V<sub>h</sub>* from a 50 Ω source: |

$$P_{av}=\frac{V_h^{2}}{8\cdot 50\,\Omega},\qquad E_{3\,m}=\frac{\sqrt{2\,\eta_0\,\mathrm{MaxU}\,P_{av}}}{r}\times 4\ (\text{channels})\times 2\ (\text{ground reflection}),\qquad \eta_0=376.7\,\Omega$$

<p align="center">
<img width="760" alt="HFSS S11 and radiation efficiency of the ESC trace and cable" src="Thermal_EMI_Analysis/EMI/Images/HFSS_ESC_cable_S11_efficiency.png" />
</p>

<p align="center">
<img width="760" alt="HFSS radiated emission of the ESC trace and cable against the limit" src="Thermal_EMI_Analysis/EMI/Images/HFSS_ESC_cable_emission_vs_limit.png" />
</p>

| HFSS result | Value |
|---|---|
| Trace + cable resonance (S11 dip) | ≈ 450 MHz |
| Radiation efficiency near resonance (P<sub>rad</sub>/P<sub>acc</sub>) | 80–90 % |
| As built, 3 ns GPIO edges | **55.4 dBµV/m at 450 MHz → fails by 8.4 dB** |
| With 330 Ω series + 68 pF to GND at J6 (~50 ns edges) | **31.0 dBµV/m → passes by 16.0 dB** |
| As built, away from resonance (30–400 MHz) | 27–37 dBµV/m (passes) |

The two methods agree on the culprit but differ in detail. The formula assumes the cable radiates efficiently at every frequency, so it over-predicts by 20–30 dB below 400 MHz. HFSS shows the cable is a poor antenna until its quarter-wave resonance near 450 MHz, where it radiates most of the power fed into it and exceeds the limit. In both cases, slowing the signal edges at J6 removes the problem. The modelled trace is shorter than the real 80 mm route, so on hardware the resonance is expected somewhat lower in frequency.

---

# Hardware Design Recommendations

| # | Change | Reason | Expected effect |
|:---:|---|---|---|
| 1 | 330 Ω series resistor + 68 pF to GND on ESC1–ESC4 at J6 | Slows 3 ns GPIO edges to ~50 ns; DShot600 (1.67 µs bit) is unaffected | −24 dB at 450 MHz; **+16 dB margin** in HFSS |
| 2 | GND stitching vias every 5–7 mm along the board edges and next to U6, C2, C4, C5 and J1 | Only one standalone GND via today; returns flow in the top pour; 34 mm tie gaps resonate near 1 GHz | Lower return-path and plane-cavity radiation; slightly cooler parts |
| 3 | USB common-mode choke on D+/D−, USB-C shield bonded to GND | 1 m cable estimated 21 dB over the limit | ~20 dB reduction at 30–100 MHz |
| 4 | 100 nF across each N20 motor and 47 nF from each terminal to the motor can | Brush arcing is broadband and not included in the models | Standard brushed-motor suppression |
| 5 | Several 100 pF capacitors between +3V3 and GND near the board edges | In1/In2 cavity resonates at 707 MHz and 1 GHz with only 305 pF of plane capacitance | Damps plane resonances |
| 6 | Firmware stall timeout / current limit on the DRV8212P outputs | Stall drives the drivers to ~93 °C at 40 °C ambient | Keeps the thermal margin under abuse |

These changes do not require a new simulation: the RC filter was already evaluated with the same HFSS model, and stitching vias can only lower temperatures and emissions. New thermal or EMI simulations are needed only if components move, the ESC routing or cable length changes, the board outline shrinks, copper pours are removed, or motor current rises above 1 A continuous. The next validation step is measurement: a near-field probe scan around J6 and the buck converter, and a thermocouple or IR-camera check of the drivers at stall.

---

# Hardware Conclusions

- The flight controller is a complete, DRC/ERC-clean 4-layer design that carries the AEKF sensor set (MPU-6050, BMP280) on an ESP32-S3, with on-board motor drivers and ESC outputs for flight.
- **Thermal:** in normal flight the hottest parts (motor drivers) reach 54 °C in still air and 45 °C under propeller wash; the worst case (stall, 40 °C) gives 93 °C, 57 K below thermal shutdown. The sensors and MCU stay near 45 °C.
- **EMI:** every on-board circuit passes CISPR 32 Class B by 13–64 dB. The ESC signal cables are the only significant radiator (HFSS: −8.4 dB at 450 MHz); a 330 Ω / 68 pF filter per channel brings them to +16 dB margin.
- The full analysis, including every equation, assumption and data file, is in [`Thermal_EMI_Analysis/Report/Thermal_EMI_Report.html`](Thermal_EMI_Analysis/Report/Thermal_EMI_Report.html), and the scripts that produced the numbers are in [`Thermal_EMI_Analysis/Scripts/`](Thermal_EMI_Analysis/Scripts/).

> **Analysis limits:** results are pre-compliance estimates, not certified measurements. The Ansys Student licence cannot import the full layout (IPC-2581 / ODB++ / Gerber), so the thermal model uses an effective-conductivity board with the real component positions, and only the worst EMI source was simulated in HFSS. Ansys solution files are not included because of their size (~600 MB); the project file in `Thermal_EMI_Analysis/Ansys_Project/` re-solves all designs.

---
