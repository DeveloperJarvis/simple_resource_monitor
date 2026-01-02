# **Low-Level Design (LLD)** of a **Simple Resource Monitor**

### **1. Overview**

The **Simple Resource Monitor** is a Python-based Command-Line Interface (CLI) tool that will continuously display system resources such as:

- **CPU Usage** (percentage)
- **RAM Usage** (percentage and available memory)
- **Disk Usage** (percentage and free space)

### **2. Components**

There are a few main components involved in this design:

- **Input Module**
- **Resource Collection Module**
- **Display Module**
- **Main Loop (CLI interaction)**

### **3. Flow of the Program**

1. **Input Module**:

   - This component handles any user input. The user will be able to initiate the resource monitor and optionally stop it.
   - CLI flags (like `--help` for help or `--exit` to stop the monitoring).

2. **Resource Collection Module**:

   - This component uses the `psutil` library to collect real-time system data.
   - We will collect data for:

     - **CPU**: `psutil.cpu_percent(interval=1)` (returns CPU usage percentage)
     - **RAM**: `psutil.virtual_memory()` (returns memory usage details)
     - **Disk**: `psutil.disk_usage('/')` (returns disk usage details)

3. **Display Module**:

   - Once the data is collected, it will be formatted and displayed to the CLI.
   - This could include a periodic update on resource usage. You may also choose to clear the screen after each update for better visual appeal.
   - **Formatting**: This could include clear labels, visual indicators like bars or simple percentage representations.

4. **Main Loop**:

   - The main loop will keep running to fetch and display the updated resource usage.
   - The loop will continuously update the usage statistics at a set interval (e.g., every 1 second) to keep the data current.
   - The loop will terminate when the user sends an exit signal (e.g., pressing `Ctrl+C` or typing an exit command).

### **4. Design Breakdown**

#### 4.1 **Modules & Their Responsibilities**

- **Resource Monitor** (Main Application):

  - **Responsibilities**:

    - Initialize and start monitoring resources.
    - Control the main monitoring loop.
    - Accept user commands for stopping or adjusting settings.

  - **Inputs**: None (just starts automatically).
  - **Outputs**: Displays resource statistics in real-time.

- **CPU Usage Collector**:

  - **Responsibilities**:

    - Retrieve the current CPU usage percentage using `psutil.cpu_percent()`.

  - **Inputs**: None.
  - **Outputs**: CPU usage percentage.

- **RAM Usage Collector**:

  - **Responsibilities**:

    - Retrieve current RAM usage using `psutil.virtual_memory()`.

  - **Inputs**: None.
  - **Outputs**: Total RAM, used RAM, and available RAM.

- **Disk Usage Collector**:

  - **Responsibilities**:

    - Retrieve disk usage details using `psutil.disk_usage()`.

  - **Inputs**: None.
  - **Outputs**: Total disk space, used space, and free space.

- **Display Formatter**:

  - **Responsibilities**:

    - Format the collected data into a user-friendly format for display in the CLI.

  - **Inputs**: Data from the resource collectors.
  - **Outputs**: Formatted output ready for display (e.g., "CPU: 42% | RAM: 68% | Disk: 33% used").

- **CLI Interaction**:

  - **Responsibilities**:

    - Handle user interactions like exiting or stopping the monitor.

  - **Inputs**: User commands from the terminal.
  - **Outputs**: Control the application based on commands (e.g., stop the loop).

#### 4.2 **Class Diagram**

The following is a simple outline of how you might structure the system using classes and their relationships:

```
ResourceMonitor
│
├── CPUUsageCollector
├── RAMUsageCollector
├── DiskUsageCollector
└── DisplayFormatter
```

1. **`ResourceMonitor`**:

   - Holds the main logic and loops.
   - Communicates with the collectors and formatter.
   - Handles user input (exit or other commands).

2. **`CPUUsageCollector`**:

   - Uses `psutil.cpu_percent()` to gather CPU usage stats.

3. **`RAMUsageCollector`**:

   - Uses `psutil.virtual_memory()` to gather RAM stats.

4. **`DiskUsageCollector`**:

   - Uses `psutil.disk_usage()` to gather disk stats.

5. **`DisplayFormatter`**:

   - Formats the collected data into readable strings for the CLI display.

### **5. Error Handling**

- **Handling psutil library errors**: Make sure to catch any potential errors with the `psutil` library if there is an issue with gathering system data (e.g., if permissions are insufficient).
- **Graceful exit**: The program should gracefully exit if the user interrupts it (e.g., using `Ctrl+C`).

### **6. Performance Considerations**

- **Interval timing**: The resource monitor should update the display at a reasonable interval (e.g., every 1 second). Make sure it doesn't overwhelm the terminal or cause performance issues.
- **Efficiency**: Avoid over-fetching data. Only fetch what’s necessary for each resource at each interval.

### **7. Example of Display Output**

```
-----------------------------------------------------
CPU Usage:  32%   |   RAM Usage:  60%   |   Disk Usage:  45%
-----------------------------------------------------
```

### **8. Execution Flow**

1. **Initialization**: The program starts and initializes all resource collectors.
2. **Monitoring Loop**: The system continuously collects and updates the CPU, RAM, and disk usage data.
3. **Display Update**: The collected data is formatted and displayed to the user.
4. **Exit Condition**: The program can be terminated by user input or manually (e.g., `Ctrl+C`).
