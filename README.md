# simple_resource_monitor

A simple Python-based resource monitoring tool that displays real-time **CPU**, **RAM**, and **Disk** usage statistics in the command line using the **psutil** library.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [License](#license)
- [Author](#author)

## Overview

**simple_resource_monitor** is a lightweight tool that continuously monitors and displays the current system resource usage, including:

- **CPU Usage** (percentage)
- **RAM Usage** (percentage and available memory)
- **Disk Usage** (percentage and free space)

This program uses the **psutil** library to collect real-time system information and presents it in a clean, readable format on the command line. It is designed for easy use and lightweight monitoring of system resources.

## Features

- **Real-Time Monitoring** of CPU, RAM, and Disk usage
- Displays data in a clean, formatted way for easy reading
- Refreshes the displayed information at regular intervals (e.g., every second)
- Simple Command Line Interface (CLI) tool with no complex setup
- Open Source under the **GPL-3.0 License**

## Requirements

- **Python 3.x** or higher
- **psutil** library for accessing system resource information

### Install psutil

You can install the required dependencies using `pip`:

```bash
pip install psutil
```

## Installation

1. Clone or download the repository:

```bash
git clone https://github.com/DeveloperJarvis/simple_resource_monitor.git
```

2. Navigate to the project directory:

```bash
cd simple_resource_monitor
```

3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

1. **Run the monitor:**

   Once the dependencies are installed, run the monitor script directly from the terminal:

   ```bash
   python simple_resource_monitor.py
   ```

   This will start the monitor and display the current **CPU**, **RAM**, and **Disk** usage.

2. **Exit the monitor:**

   To stop the monitor, press `Ctrl+C` in the terminal.

### Example Output

```
-----------------------------------------------------
CPU Usage:  32%   |   RAM Usage:  60%   |   Disk Usage:  45%
-----------------------------------------------------
```

## License

This project is licensed under the **GNU General Public License v3.0**. You can freely modify and redistribute this software under the terms of the GPL-3.0 license.

See the [LICENSE](LICENSE) file for more details.

## Author

- **Developer Jarvis (Pen Name)**
- GitHub: [https://github.com/DeveloperJarvis](https://github.com/DeveloperJarvis)
- Contact: [developerjarvis@example.com](mailto:developerjarvis@example.com)

---

_This project is an open-source tool aimed at providing simple and effective system resource monitoring for developers and system administrators._
