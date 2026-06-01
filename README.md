# 🔪 IP-Slicer

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)

```text
 _____ _____    ____  _ _                 
|     |  _  |  |    \||_|___ ___ ___ ___ 
|-   -|   __|  |  |  || |  _| -_|  _|_ -|
|_____|__|     |____/||_|_| |___|___|___|
                                         
```

An interactive subnet calculator and binary visualizer designed for network administrators, students, and system engineers. 

**IP-Slicer** takes standard IPv4 CIDR input and translates it into an aligned, color-coded binary representation, separating the network and host boundaries visually to make complex subnetting math simple to understand.

---

## 🚀 Features

- **Instant Calculations:** Instantly retrieves Network address, Broadcast address, Wildcard Mask, Usable Host range, and Host count.
- **Visual Binary Alignment:** Displays corresponding 32-bit binary representation aligned precisely for comparing IP addresses and network masks.
- **Visual Boundary Guides:** Color-codes network bits (Green) and host bits (Red) directly in your terminal to easily visualize subnets.
- **Zero External API Dependencies:** All subnetting arithmetic is calculated locally using Python's standard libraries.

---

## 🛠️ Installation & Setup

### 1. Clone the repository
Replace `YOUR_GITHUB_USERNAME` with your actual username:
```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/ip-slicer.git
cd ip-slicer
```

### 2. Set up a Virtual Environment (Optional but Recommended)
```bash
# Create virtual environment
python -m venv .venv

# Activate it (Linux/macOS)
source .venv/bin/activate

# Activate it (Windows)
.venv\Scripts\activate
```

### 3. Install dependency
```bash
pip install -r requirements.txt
```

---

## 💻 Usage

To run the calculator interactively:

```bash
python ip_slicer.py
```

Alternatively, you can pass the CIDR block directly as an argument:

```bash
python ip_slicer.py 192.168.1.50/26
```

---

## 📋 Example Terminal Output

When analyzing `192.168.1.50/26`, the program outputs a clean data grid alongside a binary alignment visualizer:

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│                       Subnet Analysis: 192.168.1.50/26                      │
├───────────────────┬────────────────┬────────────────────────────────────────┤
│ Property          │ Value          │ Binary Representation                  │
├───────────────────┼────────────────┼────────────────────────────────────────┤
│ IP Address        │ 192.168.1.50   │ 11000000.10101000.00000001.00110010    │
│ Network Mask      │ 255.255.255.192│ 11111111.11111111.11111111.11000000    │
│ Wildcard Mask     │ 0.0.0.63       │ 00000000.00000000.00000000.00111111    │
│ Network Address   │ 192.168.1.0    │ 11000000.10101000.00000001.00000000    │
│ Broadcast Address │ 192.168.1.63   │ 11000000.10101000.00000001.00111111    │
│ Usable IP Range   │ 192.168.1.1 -  │ -                                      │
│                   │ 192.168.1.62   │                                        │
│ Total Usable Hosts│ 62             │ -                                      │
└───────────────────┴────────────────┴────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│                         Binary Subnet Boundary Guide                        │
├─────────────────────────────────────────────────────────────────────────────┤
│ Prefix Length: /26                                                          │
│ The first 26 bits represent the Network portion.                            │
│ The remaining 6 bits represent the Host portion.                             │
│                                                                             │
│ Binary Boundary: 11000000.10101000.00000001.00110010                        │
│                  └────────── Network (26) ──────────┘└─ Host (6) ─┘         │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## ⚙️ How It Works

IP-Slicer parses your input string using Python's native `ipaddress` library. It validates the prefix lengths, runs a bitwise XOR (`^ 0xFFFFFFFF`) against the subnet mask to determine the wildcard values, and splits the 32-bit address spaces down the CIDR boundary to render exact binary mappings.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/YOUR_GITHUB_USERNAME/ip-slicer/issues) if you want to contribute.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.