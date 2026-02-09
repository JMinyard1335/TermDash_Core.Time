from textual.app import ComposeResult
from textual.containers import Vertical, HorizontalGroup
from textual.screen import ModalScreen
from textual.widgets import Button, Input, Static


class TimerEditorScreen(ModalScreen[int | None]):
    """Modal screen to edit a timer duration (HH:MM:SS)."""

    BINDINGS = [
        ("escape", "cancel", "Cancel"),
        ("enter", "save", "Save"),
    ]

    DEFAULT_CSS = """
    TimerEditorScreen {
        align: center middle;
    }

    #timer-editor {
        width: 64;
        padding: 2 3;
        background: $panel;
        border: round $accent;
        max-height: 90%;
    }

    #editor-title {
        text-style: bold;
        text-align: center;
        padding-bottom: 1;
    }

    #editor-help {
        color: $foreground-muted;
        text-align: center;
        padding-bottom: 2;
    }

    #time-row {
        align: center middle;
        height: auto;
        padding: 1 0 2 0;
    }

    .time-block {
        width: 14;
        align: center top;
    }

    .time-label {
        width: 14;
        text-align: center;
        color: $accent;
        padding-bottom: 1;
    }

    .time-separator {
        width: 2;
        text-align: center;
        padding-top: 2;
        color: $foreground-muted;
    }

    Input {
        width: 10;
        text-align: center;
    }

    #editor-buttons {
        dock: bottom;
        align: center middle;
        height: auto;
        padding-top: 1;
    }

    #editor-buttons Button {
        width: 18;
    }
    """

    def __init__(self, seconds: int):
        super().__init__()
        self.seconds = seconds

    def compose(self) -> ComposeResult:
        h = self.seconds // 3600
        m = (self.seconds % 3600) // 60
        s = self.seconds % 60

        with Vertical(id="timer-editor"):
            yield Static("Set Timer Duration", id="editor-title")
            yield Static(
                "Enter hours, minutes, and seconds.\nPress Enter to save, Esc to cancel.",
                id="editor-help",
            )

            with HorizontalGroup(id="time-row"):
                with Vertical(classes="time-block"):
                    yield Static("Hours", classes="time-label")
                    yield Input(value=str(h), id="hours", restrict=r"\d*")

                yield Static(":", classes="time-separator")

                with Vertical(classes="time-block"):
                    yield Static("Minutes", classes="time-label")
                    yield Input(value=f"{m:02d}", id="minutes", restrict=r"\d*")

                yield Static(":", classes="time-separator")

                with Vertical(classes="time-block"):
                    yield Static("Seconds", classes="time-label")
                    yield Input(value=f"{s:02d}", id="seconds", restrict=r"\d*")

            # Save / Cancel buttons (back + centered)
            with HorizontalGroup(id="editor-buttons"):
                yield Button("Save", id="save", variant="success")
                yield Button("Cancel", id="cancel", variant="error")

    def on_mount(self) -> None:
        hours = self.query_one("#hours", Input)
        hours.focus()
        hours.action_select_all()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        self.action_save()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        match event.button.id:
            case "cancel":
                self.dismiss(None)
            case "save":
                self.action_save()

    def action_cancel(self) -> None:
        self.dismiss(None)

    def action_save(self) -> None:
        def to_int(widget_id: str) -> int:
            text = self.query_one(widget_id, Input).value.strip()
            return int(text) if text else 0

        try:
            h = to_int("#hours")
            m = to_int("#minutes")
            s = to_int("#seconds")
        except ValueError:
            return

        h = max(0, h)
        m = max(0, min(59, m))
        s = max(0, min(59, s))

        self.dismiss(h * 3600 + m * 60 + s)
