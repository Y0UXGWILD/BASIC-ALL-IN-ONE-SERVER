# 🚀 Neon Mini-Server & Packet Inspector
**A Python-based HTTP infrastructure for real-time network traffic monitoring.**

---

## 📖 Project Overview
This project is a lightweight **Custom HTTP Server** designed to demonstrate core networking and cybersecurity principles. Beyond just serving HTML, it acts as a **Traffic Monitor**, intercepting every incoming packet to generate a detailed audit trail.

## 🛠️ Technical Stack
- **Language:** Python 3.x
- **Framework:** `http.server` (Standard Library)
- **Host:** Localhost (`127.0.0.1`)
- **Port:** `8080`
- **Logging Engine:** Custom File I/O for Data Persistence

## 🔍 Key Features

### 1. Real-Time Packet Logging
The server performs deep inspection of every GET request. Before sending a response, it captures:
* **Timestamp:** Precise date and time of connection.
* **Client IP:** The source address of the visitor.
* **Request Path:** The specific URL or file being targeted.
* **User-Agent:** Information about the device and browser used.

### 2. Data Persistence (SIEM Simulation)
Every interaction is automatically appended to `packet_logs.txt`. This simulates a **SIEM (Security Information and Event Management)** system used in banking to track unauthorized access or performance issues.

### 3. Console Monitoring
The server prints a `DEBUG` message to the terminal for every packet, providing a live "Network Operations Center" (NOC) view of current traffic.

---

## 📂 Project Structure
```text
MiniServer/
├── app.py              # Main Server Logic & Logger
├── README.md           # Project Documentation (New)
└── packet_logs.txt     # Generated Audit Trail (Auto-created)