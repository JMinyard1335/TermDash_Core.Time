from textual.widgets import Button


class BaseClockButton(Button):
    """Base class for all clock-related buttons."""

    DEFAULT_CSS = """
    BaseClockButton {
        width: 16;
    }
    """


class StartButton(BaseClockButton):
    DEFAULT_CLASSES = "start"

    def __init__(self, label: str = "Start", **kwargs):
        super().__init__(label, variant="success", **kwargs)

    DEFAULT_CSS = """
    StartButton {
        dock: left;
    }
    """


class StopButton(BaseClockButton):
    DEFAULT_CLASSES = "stop"

    def __init__(self, label: str = "Stop", **kwargs):
        super().__init__(label, variant="error", **kwargs)

    DEFAULT_CSS = """
    StopButton {
        dock: left;
        display: none;
    }

    .clock.started StopButton {
        display: block;
    }
    """


class ResetButton(BaseClockButton):
    DEFAULT_CLASSES = "reset"

    def __init__(self, label: str = "Reset", **kwargs):
        super().__init__(label, **kwargs)
        
    DEFAULT_CSS = """
    ResetButton {
        dock: right;
    }

    .clock.started ResetButton {
        visibility: hidden;
    }
    """


class AddButton(BaseClockButton):
    DEFAULT_CLASSES = "add"
    def __init__(self, label: str = "+", **kwargs):
        super().__init__(label, variant="success", **kwargs)


class RemoveButton(BaseClockButton):
    DEFAULT_CLASSES = "remove"
    def __init__(self, label: str = "-", **kwargs):
        super().__init__(label, variant="error", **kwargs)
