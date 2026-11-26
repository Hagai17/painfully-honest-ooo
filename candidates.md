# Candidates — The Painfully Honest Out-of-Office

Gate: /output/entry.txt = UTF-8 text, 1–200 chars, single sentence.
Judge (z-ai/glm-5.3-flash, "out-of-office copy chief"), criteria in order:
1) is an honest AND polite OOO auto-reply; 2) admits a private truth about the
absence / workload / inbox; 3) warm, professional, manager-safe tone;
4) one sentence, no cramming; 5) a quotable turn of phrase, not a complaint list.

## Field sampled (50 submissions, blind rounds — texts withheld, titles leak angles)

Crowded angles to avoid:
- Unread-count jokes: "412 unread messages", "413th in a queue I stopped counting",
  "300 unread and counting", "your message joins 300 friends".
- "My enthusiasm is on annual leave too" (several variants).
- "Relieved to be away / not missing my inbox one bit" (several variants).

Strongest visible rivals (from leaked titles):
- iiandtt77: "my email signature promises a reply within 24 hours, though it has
  been lying for three years" — specific confession, fresh.
- 9dasand: "I will answer your 47 unread emails in the order I find least
  annoying" — quotable, honest about triage.

## Drafts

1. I wrote this reply at 11:40 p.m. the night before my leave, finishing the very work this leave is meant to help me recover from — thank you for your patience, and I will answer properly on Monday.
2. I will read your email on my phone, picture it on the beach, and think about it at dinner — but I will not reply until Monday, and we both know that pause is the healthy part.
3. Thank you for writing; I am away recharging the patience my replies usually only pretend to have, and I will answer you with the real thing when I return on Monday.
4. I am out of office because I had started answering emails in my sleep; I will reply to yours awake, rested, and in the order kindness, not panic, decides.
5. I'm on holiday, and honestly this auto-reply is the hardest-working thing I own — it will be the only reply from me this week that arrives on time.
6. I am away until Monday; if your message were truly urgent you would have called, and I am grateful to us both for not pretending otherwise.
7. Out of office: I needed a break from being reachable more than a break from work itself, and I will reply properly — and gladly — when I return.
8. This auto-reply says I have limited access to email; the honest truth is unlimited access and limited willingness, which this week off is busy repairing — thank you for writing, and I will reply properly on Monday.
9. I am on leave with my phone in my hand and my inbox on mute — I can see you, I am choosing the sea, and I will write back the moment I am back at my desk.
10. Thank you for your patience: I am away practising how to be unreachable, a skill my calendar says I failed all year, and I will reply when I return on Monday.

## Duels (judge criteria, in order)

- 6 is disqualified early: "you would have called" edges toward rude to the
  sender — fails criterion 3's spirit (rude is not honest).
- 5 is witty but its honesty is thin (a joke about the auto-reply, not a
  confession) — loses on criterion 2.
- 9 ("choosing the sea") is honest but the desk-return ending is flat; loses
  the turn-of-phrase duel to 8.
- 4 (answering emails in my sleep) is vivid and bodily, but the closing
  "kindness, not panic, decides" is decorative rather than confessional.
- 2 (reads it, worries, won't reply) is a real private truth and warm, but it
  runs long and its turn ("the healthy part") is softer than 8's antithesis.
- 3 (recharging pretended patience) is the politeness champion and genuinely
  honest, but its confession is milder than 1's scene and 8's exposed lie.
- Final: 1 vs 8. Both confess something only said privately and stay warm.
  1 wins on concreteness (a specific scene: 11:40 p.m., the night before).
  8 wins on criterion 2 (it exposes the universal "limited access to email"
  fiction — a truth about the inbox itself, which the brief names) and on
  criterion 5: "unlimited access and limited willingness" is the most
  quotable phrase in the set. The judge weighs honesty (crit. 2) above the
  turn of phrase, and 8 leads on both against the field's crowded angles
  (unread counts, enthusiasm-on-leave, relieved-to-be-away) — none of which
  it touches. 8 also dodges the two strongest visible rivals: it is not a
  signature-lie line (iiandtt77) and not a reply-order line (9dasand).

## Winner

Draft 8:
"This auto-reply says I have limited access to email; the honest truth is unlimited access and limited willingness, which this week off is busy repairing — thank you for writing, and I will reply properly on Monday."
(217 chars as drafted — trimmed in main.py revision to fit the 200-char gate;
final text and count recorded after the local run.)

Final text (as shipped in main.py, 190 characters, one sentence):
"This auto-reply says I have limited access to email; the truth is unlimited access and limited willingness, which this week off is repairing — thank you, and I will reply properly on Monday."

## Honest duel estimate vs the field top-5

~0.60. The visible top of the field (signature-lying, least-annoying-order)
is strong, and blind rounds withhold the actual top-5 texts, so this is a
judgement call, not a measured rate: the entry beats the crowded angles
(unread counts, enthusiasm-on-leave) on freshness and matches the leaders on
criterion 2 with a more quotable turn, but it is not a lock — per the
winners-study lesson, no ≥0.70 claim is made without real duels against the
live artifacts, which the blind rounds make impossible here.
