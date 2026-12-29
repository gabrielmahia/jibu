"""Chat text is shown inside raw HTML, so markup in a question or an AI reply must arrive as text."""
from pathlib import Path

from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).resolve().parent.parent / "app.py")
BAD = '<a href="https://evil.example">Lipa hapa</a> <img src="https://evil.example/x.png">\n\n![x](https://evil.example/y.png) **sheria**'


def test_markup_in_chat_is_shown_as_text():
    at = AppTest.from_file(APP, default_timeout=60)
    at.session_state["messages"] = [{"role": "user", "content": BAD}, {"role": "assistant", "content": BAD, "lang": "sw"}]
    at.run()
    assert not at.exception
    shown = [m.value for m in at.markdown if "evil.example" in m.value]
    assert len(shown) == 2
    for s in shown:
        assert "<a " not in s and "<img" not in s and "![" not in s
        assert "**sheria**" in s   # ordinary formatting is kept
