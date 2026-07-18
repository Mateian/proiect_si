tcpapp — Raspberry Pi TCP sensor server

Overview

tcpapp is a small TCP server designed to run on a Raspberry Pi. It collects sensor and actuator data via GPIO and exposes it to TCP clients. The server broadcasts periodic readings (temperature, humidity, GPS coordinates, and sonar) and accepts simple control commands for a DC motor and a servo.

Repository layout

- tcpapp/app.py          — TCP server and main entrypoint
- tcpapp/controller_tools.py — hardware initialization and high-level control functions
- tcpapp/test.py         — simple TCP client used for manual testing
- tcpapp/components/     — sensor and actuator drivers (dht11, dcmotor, servo, gps)
- README.md              — original README (Romanian placeholder)
- README_EN.md           — this completed documentation in English

Requirements

- Hardware: Raspberry Pi with GPIO access; DHT11 sensor, DC motor driver (with PWM), servo, GPS serial device (optional)
- Python 3.7 or newer (tested on Raspberry Pi OS)
- Python package: RPi.GPIO (install on Pi via apt or pip)
- Access to /dev/serial0 for GPS (if used)

Installation

1. Clone the repository:

   git clone <repo-url>
   cd <repo-directory>

2. Prepare a Python virtual environment (optional):

   python3 -m venv .venv
   .\.venv\Scripts\activate    # Windows
   source .venv/bin/activate     # Linux / macOS / Raspberry Pi

3. Install runtime dependency on Raspberry Pi:

   # Using apt on Raspberry Pi OS (recommended):
   sudo apt update && sudo apt install -y python3-rpi.gpio

   # Or with pip (may require build tools):
   pip install RPi.GPIO

Configuration

- Server port: default 2000 (tcpapp/app.py)
- Client test script (tcpapp/test.py) contains a hardcoded server IP (set variable `ip` to the server address or edit the script before running).
- GPS: tcpapp/components/gps.py expects the GPS device at /dev/serial0. Enable and configure the Pi serial port (raspi-config) if using GPS.

Hardware wiring (high-level)

- DHT11 data pin: GPIO 4
- Servo signal pin: GPIO 17
- Motor driver: EN=GPIO25, IN1=GPIO24, IN2=GPIO23
- LED indicator: GPIO 21
- GPS: serial connected to /dev/serial0

Usage

Start the server (requires GPIO access; run as root or with proper permissions):

   sudo python3 tcpapp/app.py

Connect with the included test client (edit `ip` in tcpapp/test.py to match server IP) and run:

   python3 tcpapp/test.py

Or use netcat / telnet to connect to the server port and send single-character commands.

Protocol (commands accepted by server)

- F — run motor forward
- B — run motor backward
- L — rotate servo left
- R — rotate servo right
- S — stop motor
- q — client-side quit

The server periodically sends lines with sensor values, for example:

Temp: 23
Humidity: 55
Latitude: 44.123456
Longitude: 26.123456
Sonar: NaN

Notes and limitations

- The sonar data function returns 'NaN' (placeholder) in controller_tools.getSonarData().
- GPS requires a connected serial GPS module and correct permissions; the GPS driver reads raw NMEA from /dev/serial0.
- Code currently has no automated tests. tcpapp/test.py is a manual smoke test client.

Development

- Follow the existing code style (simple Python modules). Tests and CI are not provided.
- Changes that touch GPIO or serial code should be tested on a Raspberry Pi or with suitable hardware mocks.

Contributing

Open issues for bugs or feature requests. Create PRs from a feature branch; describe hardware used and test steps.

License

This repository has no license file. Add an appropriate open-source license (for example, MIT) before public distribution.

Contact

Open an issue in this repository for questions, bug reports, or feature requests.
