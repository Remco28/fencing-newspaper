# Pass log — Issue No. 9 (staging/weeks/next)

## 2026-11-30 evening — Frank on the Cobra photos (9:57–10:02 PM ET)

Frank (t246u, 9:57 PM ET): confirmed the solo Cobra backdrop portrait is Christina Jiang; he did not know her place; asked to include the Friday group photo and a short on how well the club was represented ("some type of team spirit stuff").

- Christina portrait caption now names her only (`christina-jiang-cobra-backdrop-2026-11-28.jpg`). Official results (still unvetted) are 23rd of 102 in Y12 Women; the club email already confirmed top 32. Place kept out of the caption (STYLE-GUIDE §0e #1).
- Group photo (`efc-cobra-syc-group-2026-11-27.jpg`) marked wanted by Frank, proposed at 2 columns. Caption names only Mila Siu and Stella Kuo; no unconfirmed names.
- New unvetted draft `desk-cobra-team-spirit-2026-11-30` ("Fifteen From the Club at Cobra," 123w), paired with the group photo. Turnout rechecked against the official-results item: 15 fencers / 25 results competed. The No. 8 preview's 16 fencers / 26 entries included Bryce Cheng, entered in Y10 Men but not in the final results — already a staging-only note; not printed.
- Budget v3 built under budget-demo/out (not committed).

## 2026-11-30 evening ingest — club newsletter "Group Class! + Congrats!" (9:38 PM ET)

Frank noted (9:31 PM ET) that the latest club newsletter had been sent around 11 and had photos. The morning passes (7:53 AM daily; 8:51 AM pre-budget) had no new mail. One new message was in the Gazette inbox:

- Club Mailchimp "Group Class! + Congrats!🏅" from elitefencersclub@111617670.mailchimpapp.com, message-ID <d0ff43e598e6fe5cb242389b7.f656c71db1.20261130144737.e712464e30.c78b50a5@mail67.atl91.mcsv.net>, received Mon Nov 30, 9:47:40 AM ET (Frank remembered it as around 11). Public URL: https://mailchi.mp/e451fb0ff5f5/group-class-congrats. DKIM/DMARC pass. Allowlisted; auto-vetted by auto-club-mailchimp. No MIME attachments; four content photos were HTML CDN embeds (mcusercontent.com). The Elite FC shield logo (500×500, displayed at 100px), Instagram/website icons, the Mailchimp badge, and a 1×1 tracking pixel were skipped.

**Text facts.** Thanksgiving greeting (no new print fact). Day sheet: all lessons Mon Nov 30 and Tue Dec 1; Musketeers Group Class Mon 4:30 PM (already past at ingest); Advanced Group Class Tue 6:00 PM (still ahead if we publish Tuesday morning) — matches the standing schedule, not re-added as a separate item. Cobra SYC highlights: Mila Siu 3rd Y12 and top 16 Y14; Christina Jiang top 32; Penny Young top 32; Josh Jeong 10th Y10 (print Joshua Jeong); Stella Kuo top 32. These confirm the six print-eligible official results already staged as fencingapi-cobra-results-2026-11-29; the email has no field sizes and is less precise on places, so that official-results item and the lead draft stay unvetted. Winter Camp "coming up on 12/27; please reach out as soon as possible" — same camp already in chat-winter-camp-reminder; urgency noted on that item, no new dates or price. No below-bar results in the email; none added to print copy.

**Photos** (all 640×480; normalized to JPEG q82, EXIF/GPS stripped, not cropped or resized):
- mila-siu-cobra-y12-podium-2026-11-28.jpg — Y12 Women's medal lineup, Sat Nov 28 2:15 PM ET. Mila Siu third from left (identified from the No. 7 Kiefer Meinhardt photos; only Elite FC fencer in the Y12 Women top 8). Proposed as the 2-column lead photo.
- cobra-syc-siu-action-2026-11-28.jpg — bout, Sat 1:14 PM ET; SIU USA on the back (almost certainly Mila; face not visible); Elite Fencers Club jacket in the foreground. Optional lead alternative.
- efc-cobra-syc-group-2026-11-27.jpg — club group, Fri Nov 27 10:11 AM ET. Mila (glasses, peace sign) and Stella Kuo identified from No. 7 photos; others unnamed pending Frank.
- christina-jiang-cobra-backdrop-2026-11-28.jpg — solo portrait, Sat 12:21 PM ET. Appears to be Christina Jiang from the No. 8 Freehold gold photo; email does not name her. Not Mila.

Staged as email-mailchimp-congrats-2026-11-30 and four media/manifest entries. Message labeled `processed`; unread cleared. No reply.

**Budget v2** built under budget-demo/out (not committed) so Frank has the podium photo on the page. Lineup updated: Mila's Y12 podium proposed at 2 columns; the other three photos in the bank.

## 2026-11-30 Monday full pass + pre-budget email pass (8:51–9:03 AM ET)

Follows the 7:53 AM daily pass (commit 9de75fc: no new mail; Maksim Milinkovic's Novi Sad places staged). Not duplicated here.

**Email (AgentMail efc.weekly)** second pass (8:51 AM ET): nothing new. No messages since the Nov. 25 club Mailchimp (already `processed`); no `unread` messages. Nothing labeled.

**FencingTracker** (2 fetches):
- Club results page (8:52 AM ET): unchanged since 7:53 AM. Cobra Challenge (Nov. 27–29) not posted yet, so no ratings info for Cobra.
- Registrations page (Monday-only check, 8:54 AM ET): Cobra gone (past). December SJCC 6/3 (was 5/3: adds Anayaa Sheth JNRWE Sat. Dec. 5) → SJCC item refreshed, new row flagged. Z1 11/7 unchanged → new Nearby board item (unvetted). Fairfax 14/6, Austin 3/1, Boston 1/1, JO + January NAC 6/3, MCW Cup 2/1 unchanged. Neil Lazar 3/2 (was 1/1). Capitol Clash 15/9 (was 13/8). February NAC 5/3 (was 2/1: adds Nico Ng DV1ME + JNRME, Amina Gore JNRWE). Duel of the East Coast 3/2 (adds Ash Shah-Mirani Y14ME). March NAC 9/6 (was 6/4: adds Remy Ng Y14ME + Y12ME, Ash Shah-Mirani Y14ME) → item refreshed. Cherry Blossom 1/1, American Challenge 4/3 unchanged. No roster additions needed (Sarah Sun, Kang Sun, Clara Liu still not printing).

**fencing-api** (10 calls, client cap reached): Cobra (12119) catalog live + live results for all 7 epee events with Elite FC entrants (final=true). Field sizes match the results-button counts on the direct USA Fencing tournament page (no mismatch). Z1 (12141) entries not cached; the live call was refused by the client cap, so Z1 names rest on FencingTracker only (unvetted). Bryce Cheng (entered Y10ME) is not in the Y10ME results; not printed.

**Cobra results vs the bar** (SYC youth = national top 32; Cobra cadet events are RCC = regional top 16): print-eligible Mila Siu 3rd/102 Y12WE (medal) and 14th/129 Y14WE; Stella Kuo 17th/129 Y14WE; Christina Jiang 23rd/102 and Penny Young 26th/102 Y12WE; Joshua Jeong 10th/43 Y10ME. Everything else below the bar, kept as staging facts only.

**AskFRED** (3 calls): upcoming near Chatham unchanged except a new far-off listing (Marcel Miernik Memorial Div II, June 6, 2027; not staged). Artdu Dec. 6 events listed; entry counts not in the API response. NJFA Dec. 1/8/29 on hold.

**Web**: USA Fencing Z1 page (direct): late (triple) fees through Dec. 10, 11:59 p.m. PT confirmed. FIE competitions calendar (headless Chrome): **Dec. 3–6 senior epee World Cup is in Tashkent**, not Vancouver as carried since Oct. 18/19 (and printed in Nos. 4 and 6); added Xiongan (Dec. 11–13, junior/cadet men) and Budapest (Dec. 18–20, junior/cadet women). FIE news: Congress panels (fie.org/news/1812) → refereeing short drafted; cadet No. 1s (1810) noted, not staged; Orléans/Tashkent preview (1814) body is JS-only. USA Fencing epee news: nothing new. Google News RSS: nothing new for epee/NJ. NJ.com HS fencing: still last season's pages.

**X** (3 calls): @FIE_fencing (Congress video, gala, ITA webinar), @njitfencing (results graphics), @CULionsFencing (nothing since Nov. 20). Leads only.

**Clean**: names via roster (Young, Penelope → Penny Young; Shah Mirani, Rahi → Rahi Shah-Mirani; WU → Caden Wu; Anayaà → Anayaa Sheth). Dropped to `dropped-2026-11-30.json`: NJFA Dec. 1 (past/hold), Xinxuewei Chen Freehold Junior and Joshua Jeong Freehold Youth (stale; offered for No. 8 and not taken). Deadlines (4 rows) and Epee on Screen (3 rows) rebuilt.

**New drafts (unvetted)**: lead "Mila Siu Wins Youth 12 Bronze at Cobra" (~158w), By the Book "Where the Strip Ends" (t.19/33–36, ~127w), FIE refereeing short "Referees Everywhere, One Set of Words" (~102w).

**Budget**: No. 9 v1 built (target Tue. Dec. 1, alt Wed. Dec. 2). Fill 16% now (vetted only); about 50% if Frank vets the proposals; low 60s with filler (Photo from History, March NAC short, classes table). Thin week apart from Cobra.

## 2026-11-30 daily email check + FencingTracker quick look (7:53 AM ET)

Monday after the Thanksgiving weekend (club was back Saturday 11/28). First weekday pass since Friday 11/27.

**Email (AgentMail efc.weekly):** no new mail. Paginated the whole inbox (70 messages); all already labeled processed. Newest remains the Wed Nov 25 club Mailchimp "Club Closed + Happy Thanksgiving!" ingested Nov. 26.

**FencingTracker** (1 fetch, club results page, 2026-11-30 7:53 AM ET): two new Elite FC results since Friday's pass, both Maksim Milinkovic at the Novi Sad junior/cadet World Cup, staged unvetted as ft-novi-sad-jc-wc-milinkovic-2026-11-26. Cadet Men's Epee (CDTME) 83rd on Nov. 26 (FT heading: Non-Designated FIE Cadet World Cup - Indiv, Men's Epee; city not in the heading; treated as Novi Sad per the adjacent junior listing and the existing Epee on Screen row). Junior Men's Epee (JNRME) 304th on Nov. 27 (Designated FIE Junior World Cup - Indiv & Team, Men's Epee - Novi Sad). No rating earned. Field sizes are not on the club page. These places miss the FIE/international top-32 print bar, so they are staging facts only — not recommended for print, and not a strong result for Frank. Freehold Youth (Jiang 1st / Jeong 3rd), Freehold November Junior (Chen 7th), and November NAC unchanged. Manchen still only Brendan Mendez; skipped per standing rule. URL: https://fencingtracker.com/club/100261977/Elite%20FC/results.

**fencing-api** (supplemental, cached club-results since 2026-11-26, club "Elite Fencers Club"): HTTP 200, source=cache, items empty (nothing cached for these World Cup results yet). No live scrape on this daily pass; Monday full pass can fetch field sizes. No API-vs-FT disagreement to flag (API had no rows).

**Epee on Screen note (for the Monday pass, not edited here):** the Novi Sad junior/cadet World Cup row (Nov. 26–29) is now past.

**Not for Frank:** no new mail, no strong new result, no entry change. Stay quiet.

## 2026-11-27 daily email check + FencingTracker quick look (7:53 AM ET)

Friday after Thanksgiving; the club is closed today (dates already confirmed and printed in No. 8; back Saturday 11/28).

**Email (AgentMail efc.weekly):** no new mail. Paginated the whole inbox (70 messages); all already labeled processed. Newest remains the Wed Nov 25 club Mailchimp "Club Closed + Happy Thanksgiving!" ingested yesterday.

**FencingTracker** (1 fetch, club results page, 2026-11-27 7:53 AM ET): unchanged versus yesterday's pass and the known pile. Newest tournament is still Freehold Fencing - November Youth Foil & Epee (Nov 22), 2 results: Jiang, Christina, Youth 12 Women's Epee, 1st (printed in No. 8); Jeong, Joshua, Youth 12 Men's Epee, 3rd (already staged unvetted as ft-freehold-nov-youth-jeong-2026-11-22). Freehold November Junior (Chen 7th) and November NAC results unchanged. Manchen still only Brendan Mendez; skipped per standing rule. No new Elite FC result staged. URL: https://fencingtracker.com/club/100261977/Elite%20FC/results.

**Not for Frank:** no new mail, no strong new result, no entry change. Stay quiet.

## 2026-11-26 daily email check + FencingTracker quick look (7:59 AM ET)

First weekday pass after the No. 8 roll-forward (commit de80458, 2026-11-24 6:05 PM ET). Thanksgiving Day.

**Email (AgentMail efc.weekly):** one new message, ingested and labeled processed. Paginated the whole inbox (70 messages); this was the only one not already labeled processed.

- Club Mailchimp "Club Closed + Happy Thanksgiving!" (Wed Nov 25, 10:07 AM ET; allowlisted, auto-vetted by auto-club-mailchimp). Message-ID <d0ff43e598e6fe5cb242389b7.f656c71db1.20261125150228.246b28dfe5.84e2d978@mail67.atl91.mcsv.net>. Public URL: https://mailchi.mp/9bb05286d612/club-closed-happy-thanksgiving. Reminds members the club is closed Wednesday 11/25, Thursday 11/26, and Friday 11/27 for the Thanksgiving holiday, and is back to the normal schedule on Saturday 11/28. Wishes families a wonderful Thanksgiving. **No new print facts** — these are the same dates already confirmed (Nov. 23 email) and printed in No. 8. The Thanksgiving item was not carried into No. 9 because the closure will have ended by publish day; this reminder is not re-added to the pile. Provenance appended on the archived item in staging/weeks/2026-11-24. Only image is the Elite FC shield logo (500×500, displayed at 100px), plus social icons and a 1×1 tracking pixel; no media extract. No attachments. No other new mail.

**FencingTracker** (1 fetch, club results page, 2026-11-26 7:56 AM ET): unchanged versus the known pile and No. 8. Newest tournament is still Freehold Fencing - November Youth Foil & Epee (Nov 22), 2 results: Jiang, Christina, Youth 12 Women's Epee, 1st (already printed in No. 8); Jeong, Joshua, Youth 12 Men's Epee, 3rd (already staged unvetted as ft-freehold-nov-youth-jeong-2026-11-22). Freehold November Junior (Chen 7th) and November NAC results unchanged; NAC already printed in No. 8. Manchen still only Brendan Mendez; skipped per standing rule. No new Elite FC result staged. URL: https://fencingtracker.com/club/100261977/Elite%20FC/results.

**Not for Frank:** no strong new result, no entry change, no fact that needs a decision. Stay quiet.
