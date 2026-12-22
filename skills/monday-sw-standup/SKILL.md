---
name: monday-sw-standup
description: Prepare or revise the Berkshire Grey RPS/RSPS Monday software-team standup PowerPoint in Box. Gather release milestones and cross-team announcements from Jira, Obsidian, and Slack, carry forward the leads' working-group slide, and review which supplemental slide sets should stay or go.
---

# Monday software team standup

Give the whole team the few things they may not already know and that change what they do this week. This is not a Jira activity report or a substitute for the group leads' updates.

## Prepare the briefing

1. Resolve the meeting date in Eastern time, the target Box deck (if it exists), and the previous **held** Monday meeting's deck. Confirm the sprint ID/name and release separately; don't infer either from a filename, calendar week, or the preceding deck. [Source discovery](references/sources.md) contains the Box folder, Obsidian paths, and Jira/Slack starting points.
2. Read Jira, the user's relevant Obsidian notes, and Slack. Compare against the previous deck and team-wide announcements. Favor new dates, release scope or cut changes, cross-team decisions, significant deployments or test results, and explicit requests of the team. Leave routine tickets and individual progress out. Already-announced items earn space only if there's new information, an imminent deadline, or a reminder the whole team needs to act on.
3. For each proposed item, know what happened or changed, whom it affects, and any real next action or deadline. Separate done, planned, and unconfirmed. A fix version or Jira status alone doesn't prove a merge or deployment. Differentiate feature complete, release cut, testing, and GA; never substitute one date for another. Use the best evidence for each claim and flag material conflicts rather than guessing. Keep source links and nuance in speaker notes or the review, not as a slide full of links.

## Build the deck

These roles are positions in the live sequence. In rollover, preserve any existing prep material and put the ready-to-present sequence after it. For a focused edit, resolve the slide number against the actual target deck.

- **Slide 1 — Cover.** Keep the previous design. For a new Monday deck, update the meeting date; don't redesign the cover on a slide-specific request.
- **Slide 2 — Last Week and This Week.** Keep the familiar two columns and blue focus bar. Left: a few brief outcomes from the past week. Right: lead with the one or two things the team should know or do this week, then other team-wide announcements worth mentioning. If a release cut is near, name the target version, say what must be reviewed/merged and by when if confirmed, and tell people to flag blockers early. Summarize the payload at a high level only when it helps that action; link detailed scope rather than listing tickets. Point to follow-up slides instead of duplicating them. The blue bar carries the week's main ask.
- **Slide 3 — Working groups.** For a new deck, copy the previous meeting's complete slide: group names, layout, order, bullets, and links. The group leads own the updates; don't infer or rewrite their plans from Jira. Tell the user the slide is carried forward for the leads. If the target already has lead edits, preserve its slide 3 instead of replacing it.
- **Slides 4+ — Supplemental sets.** Group related slides and keep the live sequence short. For rollover, send the slide 2 draft and the [one-question slide-set review](references/slide-lifecycle.md) together. Ask about uncertain announcements in the same review rather than presenting them as fact. Use true source visuals where helpful; don't promote every supporting detail to an extra slide.

## Protect the shared deck

Use the installed presentations and Box skills and the workspace's Box PowerPoint workflow. For a new Monday deck with no existing target, work from a copy of the prior deck and leave that prior Box file unchanged. Ask before creating a new file in Box unless the request already authorizes it. For an existing target, download the latest real PPTX, record file ID/version/SHA-1/ETag, and edit a separate local copy. For a narrow revision, touch only the requested slides; don't run a full rollover.

Render and check edited slides, visible order, links (including internal slide jumps), notes, and any embedded media. Resolve slide IDs through `presentation.xml` and its relationships; PowerPoint may renumber file parts. Verify untouched slides and lead edits are preserved. Before an authorized upload, re-read version, lock, and permissions. Don't upload while someone is editing or Box is locked. If the source changed mid-task, stop publication; compare against the newest saved deck and reapply only non-overlapping work in a new local draft. Ask when changes overlap or a slide-set decision no longer applies. Use a binary same-file new-version upload with `If-Match` for the working base and verify the resulting file ID, version, and SHA-1. Don't post to Slack or write to Jira or Obsidian as part of prep.

Hand off the Box link or the validated local draft, the slide that starts the live section, what the leads still need to update, and any unresolved keep/drop choices or publication blockers.
