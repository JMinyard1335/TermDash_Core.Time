from time import monotonic

from textual.app import ComposeResult
from textual.containers import HorizontalGroup
from textual.reactive import reactive
from textual.widgets import Button, Digits
from textual.events import Click


from .styles import STOPWATCH_STYLE, TIMER_STYLE
from .buttons import StartButton, StopButton, ResetButton
from .timer_editor import TimerEditorScreen


# ─────────────────────────────
# Displays
# ─────────────────────────────

class StopwatchDisplay(Digits):
    """Displays elapsed time."""

    start_time = reactive(monotonic)
    time = reactive(0.0)
    total = reactive(0.0)

    def on_mount(self) -> None:
        self.add_class("clock-display")
        self._timer = self.set_interval(1 / 60, self._tick, pause=True)

    def _tick(self) -> None:
        self.time = self.total + (monotonic() - self.start_time)

    def watch_time(self, value: float) -> None:
        minutes, seconds = divmod(value, 60)
        hours, minutes = divmod(minutes, 60)
        self.update(f"{hours:02.0f}:{minutes:02.0f}:{seconds:05.2f}")

    def start(self) -> None:
        self.start_time = monotonic()
        self._timer.resume()

    def stop(self) -> None:
        self._timer.pause()
        self.total += monotonic() - self.start_time
        self.time = self.total

    def reset(self) -> None:
        self.total = 0
        self.time = 0


class TimerDisplay(Digits):
    """Displays remaining countdown time."""

    DFAULT_CSS="""
    .clock-display {
    text-align: center;
    }
    
    .clock-display:hover {
    text-style: underline;
    color: $accent;
    }
    
    .clock.started .clock-display {
    text-style: none;
    }
    """
    
    remaining = reactive(0.0)
    running = reactive(False)

    def __init__(self, seconds: float, **kwargs):
        super().__init__(**kwargs)
        self.duration = seconds
        self.remaining = seconds

    def on_mount(self) -> None:
        self.add_class("clock-display")
        self.can_focus = True
        self._start = 0.0
        self._timer = self.set_interval(1 / 60, self._tick, pause=True)

    def _tick(self) -> None:
        elapsed = monotonic() - self._start
        self.remaining = max(self.duration - elapsed, 0)

        if self.remaining <= 0:
            self.stop()

    def watch_remaining(self, value: float) -> None:
        minutes, seconds = divmod(value, 60)
        hours, minutes = divmod(minutes, 60)
        self.update(f"{hours:02.0f}:{minutes:02.0f}:{seconds:05.2f}")

    def set_duration(self, seconds: int) -> None:
        self.duration = seconds
        self.remaining = seconds

    def start(self) -> None:
        if not self.running:
            self._start = monotonic() - (self.duration - self.remaining)
            self.running = True
            self._timer.resume()

    def stop(self) -> None:
        self.running = False
        self._timer.pause()

    def reset(self) -> None:
        self.remaining = self.duration
        self.running = False
        self._timer.pause()


# ─────────────────────────────
# Clock Containers
# ─────────────────────────────

class Stopwatch(HorizontalGroup):
    DEFAULT_CSS = STOPWATCH_STYLE
    DEFAULT_CLASSES = "clock"

    def compose(self) -> ComposeResult:
        yield StartButton("Start")
        yield StopButton("Stop")
        yield ResetButton("Reset")
        yield StopwatchDisplay()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        display = self.query_one(StopwatchDisplay)

        if event.button.has_class("start"):
            display.start()
            self.add_class("started")
            self.refresh(layout=True)

        elif event.button.has_class("stop"):
            display.stop()
            self.remove_class("started")
            self.refresh(layout=True)

        elif event.button.has_class("reset"):
            display.reset()
            self.remove_class("started")
            self.refresh(layout=True)


class Timer(HorizontalGroup):
    DEFAULT_CSS = TIMER_STYLE
    DEFAULT_CLASSES = "clock"

    def __init__(self, seconds: float = 300, **kwargs):
        super().__init__(**kwargs)
        self.seconds = seconds

    def compose(self) -> ComposeResult:
        yield Button("Start", classes="start", variant="success")
        yield Button("Pause", classes="stop", variant="error")
        yield Button("Reset", classes="reset")
        yield TimerDisplay(self.seconds)

    def on_button_pressed(self, event: Button.Pressed) -> None:
        display = self.query_one(TimerDisplay)

        if event.button.has_class("start"):
            display.start()
            self.add_class("started")

        elif event.button.has_class("stop"):
            display.stop()
            self.remove_class("started")

        elif event.button.has_class("reset"):
            display.reset()
            self.remove_class("started")

    def on_click(self, event: Click) -> None:
        if not isinstance(event.widget, TimerDisplay):
            return

        display = event.widget

        if display.running:
            return

        def apply(seconds: int | None) -> None:
            if seconds is not None:
                display.set_duration(seconds)
                self.seconds = seconds

        self.app.push_screen(
            TimerEditorScreen(int(display.duration)),
            apply,
        )


class Analog():
    pass
