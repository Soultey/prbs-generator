
# PRBS Generator & Bit Error Rate Checker

## Project Overview

A Python-based **PRBS (Pseudo Random Binary Sequence) Generator** and Bit Error Rate Checker for hardware test automation. This project demonstrates serial data generation, error detection, and real-world hardware validation, serving as both a practical utility and a showcase for robust engineering workflows.

## Features

- Generates PRBS patterns of user-specified order and length
- Configurable seed and polynomial settings
- Bit Error Rate checking against received or simulated data
- Logs errors, sync status, and statistics for analysis
- Modular file structure for extendability and test integration

## Table of Contents

- [Overview](#project-overview)
- [Features](#features)
- [Setup](#setup)
- [Usage](#usage)
- [File Structure](#file-structure)
- [Development Log](#development-log)
- [Planned Improvements](#planned-improvements)
- [Contributing](#contributing)
- [License](#license)

## Setup

```bash
# Clone the repository
git clone https://github.com/<your_username>/<your_repo_name>.git
cd <your_repo_name>

# (Optional) Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```


## Usage

1. **Run the PRBS Generator** to create a sequence:
    ```bash
    python prbs_generator.py --order 7 --length 127 --seed 42
    ```
2. **Check bit errors** using the checker script:
    ```bash
    python ber_checker.py --input sequence.bin --reference ref_sequence.bin
    ```

See command-line `--help` options for more details.

## File Structure


## Development Log

- Initial file structure committed.
- Modular design planned for generator and checker.
- Development branch created for ongoing updates.
- Next steps: Implement LFSR-based PRBS and basic BER testbench.

## Planned Improvements

- Add user-friendly GUI or config file support
- Support for multiple PRBS polynomial types
- Hardware-in-the-loop validation
- Automated test scripts and advanced error statistics

## Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss proposed updates. Any feedback, bug reports, or improvement ideas help make this project better.[4][3]

## License

Distributed under the MIT License. See `LICENSE` for more information.

