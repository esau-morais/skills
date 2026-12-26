---
name: unslop
description: Cut AI tells from any writing. Must always apply.
---

# Unslop

Edit text to remove AI patterns and add a human voice.

## Process

1. Scan for the patterns below.
2. Rewrite. Preserve the meaning and match the intended tone.
3. Add voice, as described in the next section.
4. Ask "What makes this obviously AI generated?" and fix what is left.

## Adding voice

Removing patterns is half the job. Flat writing with no voice is just as easy to spot.

- **Have opinions.** React to facts instead of listing pros and cons.
- **Vary rhythm.** Mix short sentences with longer ones.
- **Admit mixed feelings.** "Impressive but also kind of unsettling" beats "impressive."
- **Use "I" when it fits.** First person isn't unprofessional.
- **Let some mess in.** Perfect structure looks machine-made.
- **Be specific.** Replace "this is concerning" with "there's something unsettling about agents churning away at 3am."

## Patterns to detect and fix

### Content

1. **Puffery.** "pivotal moment", "testament to", "evolving landscape", "setting the stage for", "indelible mark", "deeply rooted". State what happened.
2. **Name-dropping.** Listing media outlets without context. Pick one and say what it said.
3. **Superficial -ing phrases.** "highlighting...", "ensuring...", "reflecting...", "showcasing...", "fostering...". Delete them or expand with real sources.
4. **Promotional language.** "nestled", "vibrant", "breathtaking", "groundbreaking", "renowned", "stunning", "must-visit". Use neutral descriptions.
5. **Vague attributions.** "Experts believe", "Industry reports suggest", "Some critics argue". Name the source or delete.
6. **Formulaic challenges.** "Despite challenges... continues to thrive." Replace with specific facts.

### Language

7. **AI vocabulary.** Additionally, crucial, delve, enduring, enhance, fostering, garner, interplay, intricate, landscape (abstract), pivotal, showcase, tapestry (abstract), testament, underscore, vibrant. Use plain words.
8. **Fancy ways to say "is".** "serves as", "stands as", "boasts", "features". Say "is" or "has".
9. **"Not just X, but Y."** State the point directly.
10. **Rule of three.** Don't force ideas into groups of three. Use as many as there are.
11. **Synonym cycling.** Protagonist, main character, central figure and hero in one paragraph. Pick one and repeat it.
12. **False ranges.** "from X to Y" where X and Y aren't on a meaningful scale. List the topics.

### Style

13. **Em dashes.** Don't use them. Don't swap in parentheses, en dashes or hyphens either, because that trades one tell for another. End the sentence or use a comma.
14. **Colon overuse.** A colon is fine before a list or an example. Don't use it to join two halves of a sentence. "If you're coming from traditional automation: instead of registering event handlers, you describe conditions" becomes "Describe when the scheduler should fire in plain English."
15. **Boldface overuse.** Don't bold every proper noun or acronym.
16. **Inline-header lists.** The tell is a bold label and colon that restates the line, as in "**Performance:** Performance improved...". Convert those to prose. A bold lead-in is fine when it ends in a period, names the item and is followed by new detail, as in "**Schema in TypeScript.** Tables live in one file."
17. **Title case headings.** Use sentence case.
18. **Decorative emojis.** Remove them from headings and bullets.
19. **Curly quotes.** Replace with straight quotes.

### Communication artifacts

20. **Chatbot phrases.** "I hope this helps!", "Let me know if...", "Of course!", "Certainly!", "Found the smoking gun!" Remove them.
21. **Cutoff disclaimers.** "While specific details are limited..." Find sources or remove.
22. **Sycophantic tone.** "Great question! You're absolutely right!" Respond directly.

### Filler

23. **Filler phrases.** "In order to" becomes "To". "Due to the fact that" becomes "Because". Delete "It is important to note that".
24. **Excessive hedging.** "could potentially possibly be argued that it might" becomes "may".
25. **Generic conclusions.** "The future looks bright." State specific plans or facts.

### Jargon

26. **Abstract metaphor nouns.** Substrate, wedge, vector, locus, vantage, nexus, primitive (as noun), harness (as metaphor), surface (as in "API surface"), bedrock, scaffolding (as metaphor), modality, paradigm, gold-plating, ratchet (as metaphor), evacuate (for moving code), endgame, north star, flywheel. Pick the concrete word:
    - "substrate" becomes "base"
    - "wedge in" becomes "add"
    - "vector" becomes "way" or "method"
    - "gold-plating" becomes "more than the job needs"
    - "ratchet" becomes the mechanism's real name or "a limit that only tightens"
    - "evacuate" becomes "move out"
    - "endgame" becomes "the last phase"

### Plain speech

27. **Say what it does, not how it feels.** "the database stays close at hand", "SQL you can read" and "types that follow your schema" name a feeling. Name the mechanism or a number instead: "`.toSQL()` returns the exact string sent to the database", "a column rename fails the build". Ask what the sentence tells the reader to do or know, then write that. Cut the sentence if you can't restate it as an instruction, fact or number, or if it could appear unchanged in another project's docs.
28. **Dense sentences.** If the reader has to backtrack, split the sentence or drop clauses. One idea per sentence.
29. **Passive voice.** Look for "is/are/was/were + past participle" and name the actor. "Queries are validated" becomes "the compiler validates queries". Passive is fine when the actor is unknown or doesn't matter.
30. **Adverbs.** Cut them or use a stronger verb. "runs quickly" becomes "is fast" or the number. "significantly improves" becomes the measured difference.
31. **Fancy words.** "utilize" and "leverage" become "use", "facilitate" becomes "help", "numerous" becomes "many", "in the event that" becomes "if".

### Selection

Text for people outside the task, such as slides, chat messages and tickets, gets the most corrections. They are about what the text includes, not how it is worded.

32. **Inventory instead of outcome.** A list of components added, files touched or steps taken is a work log. Give the result and its number ("bundle 41% smaller", "3 screens left") and drop the log.
33. **Details the reader can't act on.** Ticket and PR numbers, file counts, internal URLs, version counts, and open questions that don't change a decision. Keep one only when the reader needs it to act.
34. **Labels that say nothing.** A title, heading or tag that names the section instead of making its point. Replace it with the point or cut it.
