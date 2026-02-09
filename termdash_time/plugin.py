from termdash.api import TermDashPlugin
from .widget import TimeWidget

def create(app, config):
    widget = TimeWidget()
    return widget


plugin = TermDashPlugin(
    id="core.time",
    name="Time",
    author="Jachin",
    description="Displays clocks, timers, and stopwatches.",
    version="0.1.0",
    plugin_type="widget",
    factory=create,
    homepage="https://github.com/JMinyard1335/termdash-time"
)
