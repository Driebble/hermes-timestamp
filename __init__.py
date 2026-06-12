"""Live Timestamp plugin using pre_gateway_dispatch hook."""

from datetime import datetime


def _add_timestamp(event, **kwargs):
    """Prepend timestamp to user messages only.

    Bot messages pass through unchanged (return None).
    Slash commands pass through unchanged (return None).
    User messages get [MM/DD HH:MM] prepended and stored in session DB.
    """
    text = getattr(event, "text", None)
    if not text or text.startswith("/"):
        return None

    # Bot messages: pass through without timestamp (stored normally in DB)
    source = getattr(event, "source", None)
    if source and getattr(source, "is_bot", False):
        return None

    ts = datetime.now().strftime("%m/%d %H:%M")
    return {"action": "rewrite", "text": f"[{ts}]\n\n{text}"}


def register(ctx):
    ctx.register_hook("pre_gateway_dispatch", _add_timestamp)
