# hermes-timestamp

A [Hermes Agent](https://hermes-agent.nousresearch.com) plugin that prepends live timestamps to user messages.

## Features

- **Live timestamps** — prepends `[MM/DD HH:MM]` to every user message at the gateway level
- **Searchable history** — timestamps are baked into session history, making them findable via `session_search` and `lcm_grep`
- **Unobtrusive** — only touches user messages; bot messages and slash commands pass through unchanged
- **Customizable** — override format and timezone via `config.yaml`

## Installation

1. Clone the plugin into your Hermes plugins directory:
   ```bash
   git clone https://github.com/Driebble/hermes-timestamp.git ~/.hermes/plugins/hermes-timestamp
   ```
2. Enable this plugin by adding it to your `config.yaml`:
   ```yaml
   plugins:
     enabled:
       - hermes-timestamp
   ```
3. Restart your Hermes gateway process.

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

## Searching by Time

Because timestamps are stored in messages, you can search:

1. `lcm_grep` for a time anchor (e.g. `"15:00"`)
2. Get a hit with a message ID
3. Use `session_search(around_message_id=...)` to scroll around it

## Requirements

- Hermes Agent (gateway mode)
- `pytz` (for timezone support)
