STOPWATCH_STYLE = """
Stopwatch {
    background: $boost;
    height: 5;
    margin: 1;
    min-width: 50;
    padding: 1;
}

StopwatchDisplay {
    text-align: center;
    color: $foreground-muted;
    height: 3;
}

Button {
    width: 16;
}

.start {
    dock: left;
}

.stop {
    dock: left;
    display: none;
}

.reset {
    dock: right;
}

Stopwatch.started {
    background: $success-muted;
    color: $text;
}

Stopwatch.started StopwatchDisplay {
    color: $foreground;
}

Stopwatch.started .start {
    display: none;
}

Stopwatch.started .stop {
    display: block;
}

Stopwatch.started .reset {
    visibility: hidden;
}

"""


TIMER_STYLE = """
Timer {
    background: $boost;
    height: 5;
    margin: 1;
    min-width: 50;
    padding: 1;
}

TimerDisplay {
    text-align: center;
    color: $foreground-muted;
    height: 3;
}

Button {
    width: 16;
}

.start {
    dock: left;
}

.stop {
    dock: left;
    display: none;
}

.reset {
    dock: right;
}

Timer.started {
    background: $success-muted;
    color: $text;
}

Timer.started TimerDisplay {
    color: $foreground;
}

Timer.started .start {
    display: none;
}

Timer.started .stop {
    display: block;
}

Timer.started .reset {
    visibility: hidden;
}
"""


TIMEWIDGET_STYLE = """
/* ─────────────────────────────
   TimeWidget shell
   ───────────────────────────── */

TimeWidget {
    padding: 1;
    border: round $surface;
}

#time-title {
    text-style: bold;
    color: $accent;
}

#time-value {
    text-style: bold;
    color: $text;
    padding-bottom: 1;
}

/* ─────────────────────────────
   Column layout
   ───────────────────────────── */

Horizontal {
    height: 1fr;
}

.clock-column {
    height: 1fr;
    padding: 1;
    border: round $surface;
}

/* Different backgrounds per column */
.stopwatch-column {
    background: $panel;
    margin-right: 1;
}

.timer-column {
    background: $boost;
    margin-left: 1;
}

/* ─────────────────────────────
   Headers
   ───────────────────────────── */

.container-header {
    height: auto;
    align: center middle;
    padding-bottom: 1;
}

.container-title {
    width: 1fr;
    text-align: center;
    text-style: bold;
    color: $accent;
}

/* ─────────────────────────────
   Scroll areas
   ───────────────────────────── */

VerticalScroll {
    height: 1fr;
}


"""
