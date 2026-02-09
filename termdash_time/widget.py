from datetime import datetime

from textual.app import ComposeResult
from textual.containers import Vertical, Horizontal
from textual.reactive import reactive
from textual.widgets import Static
from .styles import TIMEWIDGET_STYLE
from .containers import StopwatchContainer, TimersContainer


class TimeWidget(Vertical):
    """Displays system time, stopwatches, and timers."""

    current_time: str = reactive("")
    DEFAULT_CSS = TIMEWIDGET_STYLE

    def compose(self) -> ComposeResult:
        yield Static("Local Time", id="time-title")
        yield Static("", id="time-value")

        with Horizontal():
            yield StopwatchContainer()
            yield TimersContainer()

    def on_mount(self) -> None:
        self.set_interval(1.0, self.update_time)
        self.update_time()

    def update_time(self) -> None:
        self.current_time = datetime.now().strftime(
            "%a %b %d  %I:%M:%S %p"
        )
        self.query_one("#time-value", Static).update(self.current_time)
