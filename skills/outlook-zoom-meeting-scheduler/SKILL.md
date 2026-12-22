---
name: "outlook-zoom-meeting-scheduler"
description: "Find mutually available Outlook times, schedule approved Outlook invitations with Zoom, or recommend conference rooms for existing Outlook meetings. Never book a room, change an event, or send an invitation without explicit approval."
---

# Outlook Zoom Meeting Scheduler

Use the `bga-connections` skill. For room recommendations on existing events,
use Outlook only and follow the room workflow below. For new meetings, use the
Outlook and Zoom scheduling workflow that follows it.

## Recommend conference rooms for existing meetings

Keep the meeting times unchanged. Select the connected BGA Outlook entry and
inspect its permissions. Read the requested local-date `/me/calendarView` (all
pages), including the organizer, locations, and resource attendees and their
responses. Distinguish whole-day, canceled, declined, and non-meeting blocks
from meetings, and flag overlapping meetings as alternatives. Use the applicable
office and expected onsite headcount; state assumptions if they matter.

Resolve room mailboxes through the Outlook room directory. If Places is denied,
use enabled `/users` reads or known resource attendees, then check Outlook
`/me/calendar/getSchedule` for the full meeting slots and any gaps the user
would spend in the room. An unconfirmed location label is not a booking. An
invite with only a Zoom location can still have a separate reservation: check
known rooms' busy items for the same time, organizer, and Zoom meeting ID. A
matching hold is usable for that meeting, not free for another one. Treat
ambiguous holds or unavailable free/busy data as unverified.

**Room preference order for this organizer:**

1. Anchor on verified rooms for meetings owned by others. Treat a meeting as
   changeable only if the Outlook organizer is the user, `RPS Software`,
   `RPS SW Leadership`, or `RPS SW Technical Leadership`. Verify the organizer
   identity, not the meeting title, attendee list, or the user's presence at
   the meeting. This determines what to propose, not permission to edit.
2. Minimize physical room moves across meetings the user plans to attend.
   Prefer one room for consecutive meetings over independently choosing the
   best room for each. Propose moving a changeable meeting to an adjoining
   meeting's room only if it fits and there are no conflicting holds anywhere
   in the proposed block.
3. When plans tie on moves, keep verified reservations and prefer fewer booking
   changes. When choosing a new room, filter for availability, access, capacity,
   and required equipment first. Then use these BGB room tiers:
   1. Morgan
   2. Curie, Devol, Lamarr
   3. Wang, Wright, Westinghouse
   4. Babbage
   5. MacGyver, Carver

   Rooms within a tier are tied; prefer the smallest suitable one. Use other
   suitable BGB rooms as fallbacks if none of the ranked rooms fit. At other
   offices, prefer the smallest suitable unrestricted room.

Present only useful changes and where the user can stay put. If fixed rooms
make zero moves impossible, say where the moves remain and offer joining by
Zoom from one place if in-person attendance is optional. Do not create room
holds, change existing invites, or contact organizers without explicit approval
for those actions.

## Discover and inspect

1. List BGA connections and select the connected Outlook and Zoom entries.
2. Inspect both providers' permissions before their first calls.
3. Read `/me` from Outlook for the organizer's email, timezone, and working hours.
4. Resolve attendee names through `/me/people`; do not guess email addresses.

Unless the user specifies otherwise, use a 30-minute duration and search the next
five business days.

## Find and rank times

Read availability with Outlook `POST /me/calendar/getSchedule`, including the
organizer and every required attendee. Use an interval compatible with the
meeting duration. Download the response when `bodyTruncated` is true.

Treat required attendees as available only when every covered availability slot
is `0` (free). Never penetrate an attendee's busy, tentative, or out-of-office
time.

For this organizer, apply these defaults unless the user overrides them:

- Only propose meetings entirely within 9:00 AM–5:00 PM in the organizer's
  local timezone: start at or after 9:00 AM and end at or before 5:00 PM.
- Avoid 11:30 AM through 1:00 PM local time.
- Treat events whose subject is exactly `IC Work` as penetrable.
- Never penetrate out-of-office time.
- Prefer a candidate directly before or after another non-penetrable meeting, so
  meetings are grouped together.
- If no candidate fits these hours, report that and search other dates rather
  than proposing an early or late slot.

Use `scripts/rank_meeting_times.py` for deterministic ranking when a full
`getSchedule` response is available. First rank with adjacency preferred; if no
candidate exists, present the best non-adjacent option.

Do not reveal unrelated calendar subjects or details. It is acceptable to name
the adjacent organizer meeting when explaining why a proposed slot was chosen.

## Approval gate

Before any calendar or Zoom write, present one recommended slot with the exact
date, local time, timezone, duration, attendees, and Zoom approach. Wait for
explicit user approval. A request to find time is not permission to send.

If availability may have changed materially before approval arrives, recheck the
slot before writing.

## Attach Zoom

Prefer a new one-time Zoom meeting when the Zoom connection permits meeting
creation. If it is read-only and the user did not require a unique link, read
`/users/me` and use `personal_meeting_url`. Clearly report when the personal
meeting room was used.

Place the Zoom URL both in the Outlook event's HTML body as a clickable link and
in the location. Do not label the event as a native Microsoft online meeting;
Microsoft Graph's native online-meeting provider does not represent this Zoom
link.

## Format Outlook invitations

For this organizer, default to Aptos 12 pt, black, unless requested otherwise.
Use `contentType: HTML` and apply this inline style to the body wrapper and
each list item, rather than relying on the mail client's defaults:

`font-family:Aptos,Aptos_EmbeddedFont,Aptos_MSFontService,Calibri,Helvetica,sans-serif; font-size:12pt; color:rgb(0,0,0)`

Use compact `<div>` blocks with `<div><br></div>` between sections and zero
top and bottom margins on lists. Keep links clickable and preserve any Zoom
footer's own styling. Verify the returned HTML retains the font and size.

## Create and verify the Outlook event

After approval, create the event with Outlook `POST /me/events`:

- Include the approved subject, start, end, timezone, and required attendees.
- Add a concise purpose or agenda and the Zoom link.
- Request attendee responses and allow new-time proposals.
- Use a stable `transactionId` derived from the logical meeting and approved
  start time. Reuse the exact payload and transaction ID when retrying, so a
  transient failure does not create duplicates.

If Outlook creation is disabled, stop and ask the user to enable the Outlook
create-event permission. After they ask to retry, reuse the same payload and
transaction ID.

Verify the successful response contains the intended subject, times, attendees,
and Zoom link. Report that the invitation was sent only after a successful
creation response.
