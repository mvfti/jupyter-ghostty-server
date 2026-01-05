from pathlib import Path


def setup_ghostty():
    return {
        "command": [
            "bunx",
            "run",
            Path(__file__).parents[1].joinpath("bin", "ghostty.js").as_posix(),
            "--port",
            "{port}",
        ],
        "environment": {},
        "timeout": 120,
        "launcher_entry": {
            "title": "Ghostty",
            "icon_path": Path(__file__).parent.joinpath("icons", "ghostty.svg"),
            "category": "Console",
        },
        "request_headers_override": {
            "Content-Type": "text/javascript",
        },
    }
