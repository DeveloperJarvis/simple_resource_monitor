# --------------------------------------------------
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the simple_resource_monitor Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# simple_resource_monitor - Displays CPU, RAM and disk usage
#           Skills: psutil library, CLI display
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# simple_resource_monitor MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import psutil
import time


# --------------------------------------------------
# resource monitor
# --------------------------------------------------
class ResourceMonitor:
    def __init__(self, interval=1):
        self.interval = interval
    
    def get_cpu_usage(self):
        """Returns the current CPU usage percentage."""
        try:
            cpu_usage = psutil.cpu_percent(
                interval=self.interval
            )
            return cpu_usage
        except Exception as e:
            print(f"Error in fetching CPU usage: {e}")
            return None
    
    def get_ram_usage(self):
        """
        Returns the current RAM usage percentage and
        available memory.
        """
        try:
            ram = psutil.virtual_memory()
            return ram.percent, ram.available
        except Exception as e:
            print(f"Error in fetching RAM usage {e}")
            return None, None
    
    def get_disk_usage(self):
        """
        Returns the current disk usage percentage and
        free space.
        """
        try:
            disk = psutil.disk_usage('/')
            return disk.percent, disk.free
        except Exception as e:
            print(f"Error in fetching Disk usage: {e}")
            return None, None
    
    def display_usage(self):
        """
        Display the system resource usage (CPU, RAM, Disk).
        """
        cpu_usage = self.get_cpu_usage()
        ram_usage, ram_free = self.get_ram_usage()
        disk_usage, disk_free = self.get_disk_usage()

        if (cpu_usage is None or ram_usage is None
            or disk_usage is None):
            print(
                "Error: Failed to fetch resource " +
                "usage data"
            )
            return
        
        # Formatting the output for readibility
        print("===================================")
        print(
            f"CPU Usage:   {cpu_usage}%  |  " +
            f"RAM Usage:   {ram_usage}%  |  " +
            f"DISK Usage:  {disk_usage}%"
        )
        print(
            f"Free RAM:    {ram_free / (1024 ** 2):.2f}" +
            " MB  |  Free " +
            f"Disk:  {disk_free / (1024 ** 3):.2f} GB"
        )
        print("===================================")


# --------------------------------------------------
# main function to run the monitor
# --------------------------------------------------
def run_monitor():
    monitor = ResourceMonitor(interval=1)

    try:
        while True:
            monitor.display_usage()
            # Wait 1 second before refreshing data
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nExiting Resource Monitor. Goodbye!..")


if __name__ == "__main__":
    run_monitor()
