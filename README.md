# Real-Time Network Intrusion Detection System

A college-level network intrusion detection project using Suricata, Python, SQLite, and Flask.

## Features

- Suricata-based network intrusion detection
- Custom local detection rules
- Continuous monitoring of Suricata EVE JSON alerts
- SQLite alert storage
- Simulated automated response
- Real-time Flask dashboard
- Alert severity statistics

## Project Structure

Network-IDS/
├── app.py
├── monitor.py
├── database.py
├── response.py
├── requirements.txt
├── README.md
├── rules/
│   └── local.rules
├── logs/
│   └── .gitkeep
├── database/
│   └── .gitkeep
└── templates/
    └── dashboard.html

## Requirements

- Python 3.10+
- Suricata 7/8 recommended
- An isolated or authorized lab network
- Administrative privileges may be required to capture traffic

## Setup

1. Extract the project.
2. Open a terminal in the project folder.
3. Create a virtual environment:

   python -m venv .venv

4. Activate it.

   Windows:
   .venv\Scripts\activate

   Linux/macOS:
   source .venv/bin/activate

5. Install dependencies:

   pip install -r requirements.txt

## Suricata Configuration

Copy the rules from `rules/local.rules` into your Suricata rules directory, or configure Suricata to load this file.

Set HOME_NET in suricata.yaml to your authorized laboratory network. Example:

HOME_NET: "[192.168.1.0/24]"

Enable EVE JSON alerts and write them to:

logs/eve.json

The Python monitor expects:

logs/eve.json

## Run the Python Components

Terminal 1:

python monitor.py

Terminal 2:

python app.py

Open:

http://127.0.0.1:5000

## Start Suricata

Use the configuration and network interface appropriate for your own authorized lab. Example:

sudo suricata -c /etc/suricata/suricata.yaml -i eth0

Windows and other platforms use different interface/configuration syntax.

## Safe Testing

Use only systems and networks you own or are explicitly authorized to test.

For a simple IDS rule test from a machine in your isolated lab:

ping <authorized-lab-host-ip>

The ICMP rule should create an alert in Suricata's EVE JSON output.

## Important

The response module uses a simulated block list by default. It does not modify the operating system firewall automatically.

For production deployment, firewall integration should be designed and tested separately with appropriate authorization and safeguards.
