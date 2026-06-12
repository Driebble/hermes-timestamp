# hermes-timestamp

A [Hermes Agent](https://hermes-agent.nousresearch.com) plugin that prepends live timestamps to user messages.

## What it does

Prepends `[MM/DD HH:MM]` to every user message at the gateway level before the LLM processes it. Timestamps are baked into the session history, making them searchable via `session_search` and `lcm_grep` — useful for finding messages by time.

## Installation

1. Copy `hermes-timestamp/` into your Hermes plugins directory:
   - Default profile: `~/.hermes/plugins/hermes-timestamp/`
   - Named profile: `~/.hermes/profiles/<profile>/plugins/hermes-timestamp/`

2. Enable in `config.yaml`:
   ```yaml
   plugins:
     enabled:
       - hermes-timestamp
   ```

3. Restart the gateway.

## Configuration

Override format and timezone in `config.yaml`:

```yaml
plugins:
  hermes_timestamp:
    format: "%m/%d %H:%M"       # default
    timezone: "Asia/Jakarta"    # optional (pytz timezone name)
```

## Behavior

| Message type | Action |
|---|---|
| User message | Prepends `[MM/DD HH:MM]` |
| Slash command (`/...`) | Passes through unchanged |
| Bot message | Passes through unchanged |

## Searching by time

Because timestamps are stored in messages, you can search:

1. `lcm_grep` for a time anchor (e.g. `"15:00"`)
2. Get a hit with a message ID
3. Use `session_search(around_message_id=...)` to scroll around it

## Requirements

- Hermes Agent (gateway mode)
- `pytz` (for timezone support)
