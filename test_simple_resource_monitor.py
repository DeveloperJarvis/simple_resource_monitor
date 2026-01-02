import unittest
from unittest.mock import patch, MagicMock
import psutil
from simple_resource_monitor import ResourceMonitor


class TestResourceMonitor(unittest.TestCase):
    
    def setUp(self):
        """
        Set up a ResourceMonitor instance for each test.
        """
        self.monitor = ResourceMonitor(interval=1)
    
    @patch.object(
        psutil, 'cpu_percent', return_value=45.2
    )
    def test_get_cpu_usage(self, mock_cpu_percent):
        """Test fetching CPU usage."""
        cpu_usage = self.monitor.get_cpu_usage()
        self.assertEqual(cpu_usage, 45.2)
        mock_cpu_percent.assert_called_once_with(
            interval=1
        )
    
    @patch.object(
        psutil, 'virtual_memory',
        return_value=MagicMock(
            percent=70.0,
            available=2048000000
        )
    )
    def test_get_ram_usage(self, mock_virtual_memory):
        """
        Test fetching RAM usage and available memory.
        """
        ram_usage, ram_free = self.monitor.get_ram_usage()
        self.assertEqual(ram_usage, 70.0)
        self.assertEqual(ram_free, 2048000000)
        mock_virtual_memory.assert_called_once()
    
    @patch.object(
        psutil, 'disk_usage',
        return_value=MagicMock(
            percent=80.0,
            free=1000000000
        )
    )
    def test_get_disk_usage(self, mock_disk_usage):
        """Test fetching disk usage and free space."""
        (disk_usage, 
         disk_free) = self.monitor.get_disk_usage()
        self.assertEqual(disk_usage, 80.0)
        self.assertEqual(disk_free, 1000000000)
        mock_disk_usage.assert_called_once_with('/')
    
    @patch.object(
        psutil, 'cpu_percent',
        side_effect=Exception("CPU fetch failed")
    )
    def test_get_cpu_usage_exception(
        self, mock_cpu_percent
        ):
        """
        Test handing of exception in CPU usage fetch.
        """
        cpu_usage = self.monitor.get_cpu_usage()
        self.assertIsNone(cpu_usage)
    
    @patch.object(
        psutil, 'virtual_memory',
        side_effect=Exception("RAM fetch failed")
    )
    def test_get_ram_usage(self, mock_virtual_memory):
        """
        Test handing of exception in RAM usage fetch.
        """
        ram_usage, ram_free = self.monitor.get_ram_usage()
        self.assertIsNone(ram_usage)
        self.assertIsNone(ram_free)
    
    @patch.object(
        psutil, 'disk_usage',
        side_effect=Exception("Disk fetch failed")
    )
    def test_get_disk_usage(self, mock_disk_usage):
        """
        Test handing of exception in Disk usage fetch.
        """
        (disk_usage, 
         disk_free) = self.monitor.get_disk_usage()
        self.assertIsNone(disk_usage)
        self.assertIsNone(disk_free)
    
    # # Mock sleep to avoid delays in tests
    # @patch('time.sleep', return_value=None)
    # @patch.object(ResourceMonitor, 'display_usage')
    # def test_run_monitor(
    #     self, mock_display_usage, mock_sleep
    # ):
    #     """
    #     Test the continuous display of resource usage.
    #     """
    #     mock_display_usage.reset_mock()
    #     with patch('builtins.print') as mock_print:

    #         self.monitor.display_usage()
    #         self.assertEqual(
    #             mock_display_usage.call_count, 1
    #         )
    #         mock_sleep.assert_called_once_with(1)
    #         mock_print.assert_called_with(
    #             "==================================="
    #         )

    @patch('time.sleep', return_value=None)
    @patch.object(ResourceMonitor, 'display_usage')
    def test_run_monitor_single_iteration(
        self, mock_display, mock_sleep
    ):
        """
        Test run_monitor executes display_usage and sleep
        once, then exits cleanly on KeyboardInterrupt.
        """

        # Force KeyboardInterrupt after first loop
        mock_display.side_effect = KeyboardInterrupt

        with patch('builtins.print') as mock_print:
            from simple_resource_monitor import run_monitor
            run_monitor()

            mock_display.assert_called_once()
            # sleep never reached due to interrupt
            mock_sleep.assert_not_called()
            mock_print.assert_any_call(
                "\nExiting Resource Monitor. Goodbye!.."
            )


if __name__ == "__main__":
    unittest.main()
