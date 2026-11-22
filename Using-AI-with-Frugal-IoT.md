# Using AI with Frugal IoT

Connect your own AI assistant to a Frugal IoT server and ask it about your readings. For example:

* "Show me temperature against humidity over the last week."
* "Which nodes went over their maximum last month, and for how long?"
* "Is there enough data to forecast tomorrow's humidity?"
* "Show me a map of yesterday's temperatures across the farm."

The server speaks MCP (Model Context Protocol), so any assistant that can use a remote MCP server can connect. Instructions below cover Claude and ChatGPT/Codex.

* It is read-only: the assistant cannot change a setting or send anything to a node.
* It sees only what you can already see on the dashboard.
* It runs on your own AI account, so it costs whoever runs the server nothing.

**Using another AI assistant?** We welcome instructions for it - add a section to this page, or open an issue on [frugal-iot-server](https://github.com/mitra42/frugal-iot-server/issues).

### Administrators: allow it

* Give the user both `MCP` and `READ` on the organization or project. Do this on the `Permissions` card, behind a project's `⚙`.
  * `MCP` allows that organization's data to go to the user's AI assistant.
  * Granting `MCP` never shows anyone anything that their `READ` does not.
* `MCP` and `READ` granted to everyone apply to every registered user.
* To stop a user, remove their `MCP`. Their token keeps existing but reads nothing.

### Users: make a token

* Click a project's `⚙` and open the `AI assistants` card.
* Make a token, named for where it will be used, e.g. `laptop`.
* Copy it straight away. It is shown once, and the server keeps only a hash.
* Treat it like a password: anyone who has it can read what you can. If it may have leaked, revoke it on the same card and make another.

In the instructions below:
* `<server>` is your server, e.g. `frugaliot.naturalinnovation.org`
* `<token>` is the token you made, starting `fiot_`

### Connect: Claude Code

Run the command the card shows when you make a token:

```
claude mcp add --scope user --transport http frugal-iot https://<server>/mcp --header "Authorization: Bearer <token>"
```

* `--scope user` makes it available in every folder. Without it, the server is added only for the folder the terminal is in.
* Check it with `/mcp` in a new session.

### Connect: Claude Desktop

This uses the `mcp-remote` bridge, so [Node.js](https://nodejs.org) must be installed.

1. Open the configuration file: Claude Desktop → `Settings` → `Developer` → `Edit Config`. On a Mac, `Settings` is in the menu bar.
   * It is `claude_desktop_config.json`:
     * on a Mac, in `~/Library/Application Support/Claude/`
     * on Windows, in `%APPDATA%\Claude\`
2. Add `frugal-iot` inside `mcpServers`. If the file is empty, use all of this:

   ```json
   {
     "mcpServers": {
       "frugal-iot": {
         "command": "npx",
         "args": ["mcp-remote", "https://<server>/mcp", "--header", "Authorization:${AUTH}"],
         "env": { "AUTH": "Bearer <token>" }
       }
     }
   }
   ```
3. Quit and restart Claude Desktop.

### Connect: Codex, and the ChatGPT desktop app

These share one configuration file, `~/.codex/config.toml`. That is `%USERPROFILE%\.codex\config.toml` on Windows.

1. Add this to the file:

   ```toml
   [mcp_servers.frugal-iot]
   url = "https://<server>/mcp"
   http_headers = { "Authorization" = "Bearer <token>" }
   ```
   * To keep the token out of the file, use `bearer_token_env_var = "FRUGAL_IOT_TOKEN"` instead of `http_headers`, and set that environment variable to the token, without `Bearer`.
2. Restart Codex or the app.

See OpenAI's [MCP documentation](https://learn.chatgpt.com/docs/extend/mcp) for details.

### Not yet supported: claude.ai and ChatGPT on the web or a phone

These connect only through a login flow (OAuth), which the server does not have yet.

### What the assistant can ask

| Tool | Answers |
|---|---|
| `list_scope` | The organizations, projects and nodes you can ask about, when each node was last heard from, and where it is |
| `describe_node` | A node's fields and units, current values, its configured min and max, which days have readings, and where it is |
| `get_series` | Readings over a period: every reading, or in buckets of mean, min, max and count |
| `summarize_field` | One field across many nodes: statistics, and how long each spent above its max or below its min |
| `graph_link` | A link to a live chart of the same readings on the server |
| `map_link` | A link to a live map of the same readings: each node a pin, coloured by its value |

### Chart and map links

* The assistant can draw its own charts. It also gives a link to a live chart on the server (`/dashboard/graph.html`), which you can keep or send on.
* Ask for a map and it gives a link to `/dashboard/map.html`, for the same readings shown where each node is.
* Neither link carries access of its own. Each shows only what the person opening it may read, and sends anyone not logged in to the login page first.
* The devices, `from`, `to`, `bucket`, `tz` and `title` are in the address, and can be edited.
  * `from` and `to` may be relative, e.g. `from=-7d`, for a link you keep that should always show the latest week.
  * In a device, write `+` as `%2B`, e.g. `dev/lotus/%2B/sht/temperature`. A bare `+` in an address is read as a space.

### Maps

* **Where a node is:** from its GPS while it has a fix, otherwise the location set for it on the dashboard. A node with neither is listed under the map.
* **A set location has no history.** A node that was moved and set again is shown at its new place for the whole period.
* **A GPS node is shown where it was in each bucket:** its pin at the average position, with a shaded box over everywhere it went if it moved more than about 25 m.
  * The box covers every place the node was in that bucket, and the ground between them. A node tested in two places, then switched off, shows a box spanning both, though it never crossed the middle.
* **It opens on the whole period.** The slider steps through the buckets, and `Mean`, `Min` and `Max` choose what colours the pins. The colour scale stays the same throughout, so colours can be compared across time.
  * One node reporting nonsense, such as a failed sensor reading 0, stretches the scale and washes out the colours of the rest.
* **Click a pin** for its readings in that bucket and a link to its chart.

### Things to know

* **"Over its maximum" means the max configured for that node on the dashboard.** Only today's setting is known, so last month's readings are compared with today's max.
* **Time spent over a limit is an estimate.** Each reading counts until the next one, for at most an hour, so a node that stops reporting leaves a gap.
* **Times are when the server received a reading,** not when the node measured it.
* **A request that is too big is refused, with a message saying what to change,** such as a larger bucket or a shorter period. Assistants normally adjust and ask again.
* **A few requests can run at once, and each user has an hourly limit.**

### Running a server

* **The server needs no setup:** `/mcp` is part of `frugal-iot-server`.
* **Behind a reverse proxy, set `baseurl` in `config.d/server.yaml`** to the server's public address, e.g. `https://frugaliot.example.org`. Without it, chart links point at the proxy's `127.0.0.1:8080`.
* **Configured min and max for each node need frugal-iot-logger 2.0.15 or later.** Older loggers work, but report no limits.
* **Every tool call is logged** to `logs/mcp/<day>.jsonl`, never served, readable only by the server's user, and deleted after 90 days. Each line records who called, which tool, its arguments, the time taken, what was read and returned, and why a call was refused.
  * `npx --no frugal-iot-mcp-log` summarises the last week: calls by tool and user, refusals by reason, the slowest calls, and calls that read far more than they returned.
  * `npx --no frugal-iot-mcp-log 30 raw` lists every call in the last 30 days.
  * `mcplog` in `config.d/server.yaml` sets where the log is kept and for how long, or turns it off.
* **A logged-in dashboard session is accepted as well as a token.** It is the same user, so it widens nothing. Set `MCP_ACCEPTS_SESSION` to `false` in `lib/mcp.js` to accept tokens only.
