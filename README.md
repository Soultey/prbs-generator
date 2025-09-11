# SERDES Characterization Toolbox

A Python toolkit for SERDES (Serializer/Deserializer) link characterization, including Pseudo-Random Binary Sequence (PRBS) generation, noisy channel simulation, and Bit Error Rate (BER) calculation and analysis.

---

## Table of Contents

- [Project Overview](#project-overview)  
- [Features](#features)  
- [Installation](#installation)  
- [Usage](#usage)  
- [Testing](#testing)  
- [Technologies](#technologies)  
- [Contributing](#contributing)  
- [Author](#author)  
- [License](#license)  

---

## Project Overview

This project implements a flexible PRBS generator supporting several standard polynomial configurations (PRBS7, PRBS9, PRBS15, PRBS23), simulates transmission over a configurable noisy channel (bit errors, jitter, delay), and calculates the bit error rate to quantify link quality.

It is designed to aid engineers in validating and characterizing SERDES links and other high-speed digital interfaces by modeling realistic transmission impairments and analyzing error performance.

---

## Features

- PRBS generation using Linear Feedback Shift Registers (LFSRs) with selectable polynomials and seed values.
- Noise simulation including configurable bit error rate, jitter window reordering, and delay with zeros or random padding bits.
- BER calculation with threshold-based error flagging.
- Command-line interface (CLI) with flexible argument options.
- Comprehensive pytest test suite covering units, integration, and CLI behavior.

---

## Installation

1. Clone this repository:
   ```
   git clone https://github.com/Soultey/prbs-generator.git
   cd prbs-generator
   ```

2. (Optional) Create and activate a Python virtual environment:
   ```
   python -m venv .venv
   source .venv/bin/activate  # Linux/macOS
   .venv\Scripts\activate     # Windows
   ```

3. Install dependencies (if any, e.g., pytest for testing):
   ```
   pip install -r requirements.txt
   ```

---

## Usage

Run the main program from the command line with optional arguments:

```
python main.py [OPTIONS]
```

### Key options:

- `--poly` : PRBS polynomial type (`PRBS7`, `PRBS9`, `PRBS15`, `PRBS23`) (default: `PRBS7`)
- `--seed` : Initial seed for LFSR (supports hex, default: `0x7F`)
- `--length` : Length of PRBS sequence (default: 100)
- `--bit-error-rate` : Bit error rate for channel noise (0.0 to 1.0, default: 0.0)
- `--jitter-max` : Maximum jitter window size (default: 1)
- `--delay-bits` : Number of bits delayed by the channel (default: 0)
- `--delay-mode` : Delay padding mode (`zeros` or `random`) (default: `zeros`)
- `--error-threshold` : Max allowable bit errors before flag (default: 0)
- `--summary` : Show summary output instead of full sequences

Example:

```
python main.py --poly PRBS15 --length 500 --bit-error-rate 0.01 --summary
```

---

## Testing

Run all unit and integration tests with pytest:

```
pytest tests/ --verbose
```

This executes tests covering PRBS generation, channel simulations, BER verification, and CLI workflows for robust code validation.

---

## Technologies

- Python 3.12+
- pytest for testing and test automation
- Standard Python libraries (`argparse`, `random`, `subprocess`, `sys`, `os`)

---

## Contributing

Contributions are welcome! Please open issues or pull requests for bug fixes, enhancements, or feature requests.

General guidelines:

- Follow PEP 8 style conventions.
- Write clear, descriptive commit messages.
- Include tests for new functionality.
- Document new modules or significant changes.

---

## Author

Alexander [Your Last Name]

Contact: alexander@example.com  
GitHub: [YourGitHubUsername]

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

```
