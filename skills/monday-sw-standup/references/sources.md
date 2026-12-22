# Where to look

Use authenticated company sources. Don't send private identifiers, note content, or search terms to public search. If a source is unavailable, say which one and what remains unverified; don't interpret missing results as “nothing happened.”

## Recent decks in Box

- Folder: `https://berkshiregrey.app.box.com/folder/340006652972` (`RPS Program / RSPS / 01 - Software / 02 - Presentations / MondayStandups`).
- List actual folder items. Files commonly use `YYYYMMDD.pptx`. Match the requested meeting date first, then use the nearest prior held meeting (holiday skips are normal). Prefer a user-designated file when given. Inspect cover/title and actual slide order; neither Box modified time nor a stale date copied onto the cover proves meeting date.
- Use the prior deck to recognize the format, detect repeated announcements, and inventory supplemental sets. Its status bullets are historical, not evidence for the new week.

## Jira and release planning

- Use the `bga-connections` skill per workspace instructions. List connections, use the concrete ID for `jira:default`, and check permissions before calls. Default project is `RSPS`; expand only when a credible announcement points to a linked project.
- Resolve named sprint/version IDs. Search the relevant sprint, named release's `fixVersion`, and significant recent completions, blocker changes, or planned deployments since the previous team meeting. Use bounded/paginated reads and open the relevant issue, links, or comments only when they clarify impact. A known issue's sprint field can resolve the sprint if Agile scopes are unavailable.
- Start with the project's release/version listing and any release plan linked by the team. For release milestones, follow the release lead's relevant announcement or authoritative schedule. Confluence, when needed for linked plans, uses `confluence:default` through BGA. A Jira release date may mean GA, not the branch cut. A fix-version JQL result is tracked scope, not a list of guaranteed deliveries.
- Follow the workspace's ticket-key/summary/link convention if citing tasks in chat. Put detailed references in notes, not slide 2.

## Obsidian

- Vault: `~/Documents/Obsidian Vault`. Start in `Standups and Syncs/<year>`; check both years when the interval crosses January. Read the last Monday/sprint kickoff and subsequent relevant syncs. Use meeting dates from filenames/headings first (syncing changes filesystem timestamps). Start with **Announcements**, **Action**, decisions, and concise summaries, then open only relevant linked notes. Check `Roadmaps` and targeted `Misc Meetings` notes only for context tied to this briefing.
- Keep vault access read-only and bounded. Exclude unrelated personal/people notes and sensitive deliberations; a private note is a lead, not permission to announce it. Don't treat a generated meeting summary as definitive on names, dates, or decisions. Confirm significant announcements elsewhere or with the user.

## Slack

- Start with `#rps-software-sprint` (`G0181205PL5`) to find team-wide announcements and the prior baseline of what people have already been told. Check `#rps-sw-leadership` (`C0CK6A8Q9KR`), `#rps-sw-leadership-technical` (`C0CKPJWBW9X`), and `#rps-sqa` (`CDYGX8Y6L`) when relevant to releases, testing, or decisions. Use the installed Slack connector or an approved BGA Slack connection; check access rather than assuming a channel is public.
- Search from the last held Monday through prep time for concrete versions, `release cut`, testing complete, site deployments, announcements, changes to priorities, and follow-ups. Widen the date range only to confirm an earlier decision or upcoming date. Open the source thread, read replies for correction or confirmation, and retain a permalink.
- A message from a restricted leadership channel can identify a topic worth checking. Don't quote it, link it on a team slide, or present private material as team-facing without approved wording or a shareable source.
