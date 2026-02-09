from textual.app import ComposeResult
from textual.containers import Vertical, Horizontal, VerticalScroll
from textual.widgets import Button, Static

from .clocks import Stopwatch, Timer
from .buttons import AddButton, RemoveButton


class StopwatchContainer(Vertical):
    """Manages a collection of stopwatches."""

    # IMPORTANT: semantic classes, not widget-type CSS
    DEFAULT_CLASSES = "clock-column stopwatch-column"

    def compose(self) -> ComposeResult:
        with Horizontal(classes="container-header"):
            yield Static("Stopwatches", classes="container-title")
            yield AddButton(id="add")
            yield RemoveButton(id="remove")

        self.list = VerticalScroll()
        yield self.list

    def on_mount(self) -> None:
        for _ in range(3):
            self.add_stopwatch()

    def add_stopwatch(self) -> None:
        self.list.mount(Stopwatch())

    def remove_stopwatch(self) -> None:
        stopwatches = self.list.query(Stopwatch)
        if stopwatches:
            stopwatches.last().remove()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "add":
            self.add_stopwatch()
        elif event.button.id == "remove":
            self.remove_stopwatch()


class TimersContainer(Vertical):
    """Manages a collection of timers."""

    DEFAULT_CLASSES = "clock-column timer-column"

    def compose(self) -> ComposeResult:
        with Horizontal(classes="container-header"):
            yield Static("Timers", classes="container-title")
            yield AddButton(id="add")
            yield RemoveButton(id="remove")

        self.list = VerticalScroll()
        yield self.list

    def on_mount(self) -> None:
        self.add_timer(300)
        self.add_timer(300)
        self.add_timer(200)

    def add_timer(self, seconds: int = 300) -> None:
        self.list.mount(Timer(seconds))

    def remove_timer(self) -> None:
        timers = self.list.query(Timer)
        if timers:
            timers.last().remove()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "add":
            self.add_timer()
        elif event.button.id == "remove":
            self.remove_timer()
