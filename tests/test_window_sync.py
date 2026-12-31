"""Exercise the sync callbacks without opening windows or making network requests."""
import unittest
from unittest.mock import Mock, patch

from window_sync import SyncMixin


class WindowSyncTests(unittest.TestCase):
    def setUp(self):
        self.window = SyncMixin()
        self.window.git = Mock()
        self.window.telemetry = Mock(token="")
        self.window._sync_busy = False
        self.window._last_fetch_time = 0
        self.window._set_sync_busy = Mock()

    def test_disabled_auto_fetch_also_blocks_startup_and_switch(self):
        self.window.config = {"auto_fetch_minutes": 0}
        self.window._do_fetch = Mock()
        self.window._auto_fetch_tick()
        self.window._auto_fetch_tick(force=True)
        self.window._do_fetch.assert_not_called()
        self.window.config["auto_fetch_minutes"] = 5
        self.window._auto_fetch_tick(force=True)
        self.window._do_fetch.assert_called_once_with(silent=True)

    def test_fetch_keeps_original_engine_and_ignores_stale_result(self):
        original = self.window.git
        original.fetch.return_value = (True, "done")
        with patch("window_sync.threading.Thread") as thread, patch("window_sync.GLib.idle_add") as idle:
            self.window._do_fetch(silent=True)
            self.window.git = Mock()
            thread.call_args.kwargs["target"]()
            idle.call_args.args[0]()
        original.fetch.assert_called_once()
        self.window.git.fetch.assert_not_called()
        self.assertEqual(self.window._last_fetch_time, 0)
        self.window._set_sync_busy.assert_called_with(False)
