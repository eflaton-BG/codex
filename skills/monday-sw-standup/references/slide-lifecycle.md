# Supplemental slide-set review

Use this for Monday rollover or a request to reorganize the live sequence. Skip it for a focused slide edit. Slides 1–3 are fixed roles, not candidates.

1. Run `scripts/inventory_pptx.py <downloaded.pptx>` with Python 3 to get the saved order, slide IDs, native section names when present, title hints, and hidden state. Inspect slides with missing or vague title hints; use the actual section/topic, not individual slide numbers, as the decision unit. Identify prep or already-hidden archive material separately and leave it alone. A live blank or unlabeled slide should not be removed without checking its purpose.
2. Propose a default for each set. **Keep this week** for still-active follow-ups; **Keep recurring** for standing reference/process material; **Drop from the live deck** for dated recaps, concluded announcements, or expired reminders; **Refresh** for recurring material with stale details; **Add** for new material needing its own slide(s). No set is automatically recurring just because it appeared twice. A still-open action can move to slide 2 instead of carrying an entire dated set forward.
3. Ask one compact question with ranges for orientation and stable letter labels for replying. Include already-approved recurring items as a summary rather than making the user reapprove them every week. For example:

   | Set | Proposed | Why |
   | --- | --- | --- |
   | A · Hackathon recap, slides 4–6 | Drop this week | One-time demo; keep any release-bound carry-over on slide 2 |
   | B · Roadmaps, slide 7 | Keep this week | Working-group decision still pending |
   | C · Release tracking, slide 9 | Keep recurring | Standing instructions for the team |

   **“Use these recommendations, or reply with overrides such as ‘A keep this week, B drop, C recurring’?”** A clear “use recommendations” approves the displayed choices. Don't interpret silence as approval. While waiting, slide 2 and a local draft can be prepared, but don't remove, hide, or reorder unapproved sets in the shared deck. “Drop” means omit from the new week's copy or approved live sequence—not delete the previous Box file or its history. Hide/archive rather than destroy when requested or when a cross-reference must be preserved; validate or update links.
4. Read and maintain a small local `slide-lifecycle.json` across runs. Use the user-designated path or `${XDG_STATE_HOME:-$HOME/.local/state}/monday-sw-standup/slide-lifecycle.json`; never use a temporary path as if it were persistent. Write only approved decisions. If the persistent path isn't writable, keep a sidecar with the draft and tell the user it won't be found automatically next time. Don't post a sidecar to Box or write to the vault. Store only meeting/deck identifiers and slide-set metadata, not researched content. Reuse `recurring` only for the same identifiable set; preserve standing decisions that weren't under review. `keep-this-week` and `drop` apply to that meeting only. Slide position is not identity, and slide IDs are scoped to a deck; use lineage and section, titles, or actual content to match across copies. Reconfirm if the set can't be matched, has materially changed, or its review date is due. If no prior decisions are available, propose them, never infer prior approval.

Recommended sidecar fields:

```json
{
  "meeting_date": "YYYY-MM-DD",
  "source": {"file_id": "...", "version_id": "..."},
  "output": {"file_id": "...", "version_id": "..."},
  "sets": [
    {"title": "Release tracking", "slide_ids": ["..."], "titles": ["Jira Release Tracking"], "decision": "recurring", "review_on": null}
  ]
}
```
