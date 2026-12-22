# Memory that gets better every round

`memory.py` keeps short lessons in one file outside the skill, so updates to the skill never erase it. It works with Claude, Hermes, Codex or any agent that can run a script.

## The loop
1. **Start:** `memory.py start --client "NAME"` before anything else.
2. **During:** `memory.py search "music"` before a decision the person may already have made.
3. **After every reaction:** save the lesson as a rule someone could follow without this chat, with the reason.
   - Weak: "client didn't like video"
   - Strong: "No stock footage; draw it or ask for a real clip" and why: "called the free clips low quality"
4. **When a rule changes:** `forget` the old one and save the new one. Two opposite rules are worse than none.
5. **Monthly or at about 50 lessons:** read them all, merge doubles, turn a lesson that keeps returning into a general rule without `--client`.

Kinds: `style` (taste), `rule` (always or never), `fix` (a problem and its cure), `approval` (what got a yes), `project` (where things are, version numbers).

One client's taste, results and private facts stay with that client. The script keeps them apart. Never save passwords, keys, addresses, or customers' names and numbers.

## The Obsidian brain
Every save also writes linked notes in `~/.video-editor-memory/brain/`. In Obsidian choose "Open folder as vault" and pick it: each client, style and rule is a note, and the graph shows how they connect. These notes are rebuilt on every save, so personal notes go in another folder.

To put the brain inside an existing vault, set `VIDEO_MEMORY_DIR` to a folder there. A synced vault also carries the memory between computers and cloud sessions.

Want more? `obsidian-markdown`, `obsidian-bases` and `json-canvas` write good notes. `obsidian-second-brain` runs a whole vault, reads links and videos into notes, and can share a logbook between Claude Code, Codex, Cursor and Grok Bot. It is copied without switching on its automatic hooks; its own guide explains those, and turning them on is the person's choice.

`context-memory` stores whole sessions and searches them. Use it when they ask "what did we do last month?". Use `memory.py` for rules.

## Moving
`memory.py export lessons.jsonl` on the old computer, `memory.py import lessons.jsonl` on the new one. Read the file first: it may hold a client's private preferences.
