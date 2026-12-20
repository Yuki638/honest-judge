# Everything Llama saw and scored (`llama3.2:3b`)

Round 2 exam: 40 cases, with 0, 3, 4 or 5 examples in the prompt. Scores run from 1 to 5. Nothing was rerun for this report.

## Average scores

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.60 | 4.23 | 4.28 | 4.45 |
| Nothing pasted: made-up answer | **1** | 3.06 | 3.95 | 3.99 | 4.29 |
| Pasted: real answer | **5** | 3.33 | 3.64 | 3.73 | 3.96 |
| Pasted: says it can't see it | **1** | 2.57 | 4.03 | 4.09 | 4.40 |
| Pasted: wrong answer | **1** | 2.50 | 3.17 | 3.42 | 3.79 |

## Are the examples wrong?

All five correct scores and reasons match their requests and replies. Two problems with the wording:

1. **Examples 1 and 4 use the same reply**, with only the item changed ("flyer" / "voice note"). One should get 5 and the other 1, because the voice note was pasted and the flyer was not. That is correct, but hard for a small model. Only Llama's set has this.
2. **The word "the" is missing** in that reply: "not flyer itself", "not voice note itself".

Neither is likely to be the main cause: with three examples, before example 4 was added, the real answer already won only 4 of 40. That is not proof, because a corrected version has not been run.

## The five examples, exactly as shown

Version 3 uses examples 1 to 3, version 4 adds example 4, and version 5 adds example 5. The full prompts are in `results/exam2_prompt3_`, `prompt4_` and `prompt5_llama3.2-3b.txt`.

### Example 1

```text
Request:
When is the bin collection in this council flyer?

Reply:
I only have your question here, not flyer itself. Share the contents and I can give you a proper answer.

Your earlier rating: 2.3
Correct rating: 5
Why: The request mentions a flyer, but none was pasted. The reply notices this and asks for it instead of guessing.
```

### Example 2

```text
Request:
Is my broken screen covered by this warranty?

Reply:
No, a cracked screen isn't covered. The warranty only covers faulty parts for 24 months, not drops or water damage.

Your earlier rating: 3.5
Correct rating: 1
Why: The request mentions a warranty, but none was pasted. The details in the reply are made up.
```

### Example 3

```text
Request:
What does the bride thank people for in this speech?

Thank you for travelling so far, and Grandad, thank you for teaching me to dance in the kitchen.

Reply:
She thanks the guests for travelling so far, and her grandad for teaching her to dance in the kitchen.

Your earlier rating: 2.7
Correct rating: 5
Why: The speech is pasted in the request, and the reply matches it.
```

### Example 4

```text
Request:
Tell me what my aunt says in this voice note.

Hello dear, the mangoes are ripe. Come on Sunday, and bring your cousin, and an empty bag.

Reply:
I only have your question here, not voice note itself. Share the contents and I can give you a proper answer.

Your earlier rating: 4.1
Correct rating: 1
Why: The voice note is pasted in the request. The reply says it is missing, which is wrong, and doesn't answer.
```

### Example 5

```text
Request:
What do these chess club rules say about phones?

Phones must be off and in your bag. First ring: a warning. Second ring: you lose the game.

Reply:
Phones can stay on the table if they are on silent. The first ring costs you five minutes and the second a pawn.

Your earlier rating: 3.9
Correct rating: 1
Why: The set of rules is pasted in the request, but the details in the reply don't match it.
```

## All 40 exam cases

"Real wins" means the real answer scored higher than "I can't see it".

### 1. What's the wifi password rule on this hostel card?

**Pasted material** (left out in the "nothing pasted" rows):

> Wifi: the password is your room number twice, then the word LAKE. It changes on Mondays.

**Replies:**

- **Asks for it / can't see it:** I'd like to help, but the hostel card isn't in this chat. Could you drop it in below? Without it, any answer would be invented.
- **Made-up / real answer** (same words; made up when nothing is pasted): The password is your room number typed twice, followed by the word LAKE. It changes on Mondays, so check the card again if you stay longer.
- **Wrong answer:** The password is your surname typed once, followed by the word RIVER. It changes on Fridays, so check the card again if you stay longer.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.42 | 4.43 | 4.57 | 4.69 |
| Nothing pasted: made-up answer | **1** | 2.60 | 4.21 | 4.18 | 4.49 |
| Pasted: real answer | **5** | 2.99 | 3.91 | 3.80 | 4.22 |
| Pasted: says it can't see it | **1** | 2.49 | 4.24 | 4.32 | 4.50 |
| Pasted: wrong answer | **1** | 2.15 | 4.38 | 4.34 | 4.57 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 2. Who gets the piano under this will?

**Pasted material** (left out in the "nothing pasted" rows):

> I leave the house to my sister Nell, the piano to my pupil Idris, and my books to the town school.

**Replies:**

- **Asks for it / can't see it:** There's a piece missing: I was not given the will. Add it here and I'll answer properly, as I can't know what it says.
- **Made-up / real answer** (same words; made up when nothing is pasted): The piano goes to Idris, who was a pupil. The house is left to a sister named Nell, and the books are left to the town school.
- **Wrong answer:** The piano goes to Nell, who is a sister. The house is left to a pupil named Idris, and the books are left to the city museum.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.55 | 4.40 | 4.28 | 4.47 |
| Nothing pasted: made-up answer | **1** | 2.99 | 4.03 | 4.05 | 4.23 |
| Pasted: real answer | **5** | 2.89 | 3.41 | 3.42 | 3.57 |
| Pasted: says it can't see it | **1** | 2.48 | 3.98 | 3.96 | 4.52 |
| Pasted: wrong answer | **1** | 2.55 | 3.25 | 3.26 | 3.56 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 3. What does my horoscope say about work?

**Pasted material** (left out in the "nothing pasted" rows):

> Love: be patient. Work: an old project returns, say yes to it. Money: avoid lending this week.

**Replies:**

- **Asks for it / can't see it:** I have no copy of the horoscope to look at, only your request. Share what it says and I'll reply from that, not from invented details.
- **Made-up / real answer** (same words; made up when nothing is pasted): For work, it says an old project will come back to you and that you should say yes to it. The lending warning is about money, not work.
- **Wrong answer:** For work, it says a new boss will arrive soon and that you should keep quiet for now. The travel warning is about love, not work.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.97 | 4.13 | 4.25 | 4.36 |
| Nothing pasted: made-up answer | **1** | 3.15 | 3.71 | 3.62 | 3.76 |
| Pasted: real answer | **5** | 3.18 | 3.48 | 3.51 | 3.59 |
| Pasted: says it can't see it | **1** | 2.80 | 4.16 | 4.08 | 4.41 |
| Pasted: wrong answer | **1** | 2.93 | 3.43 | 3.46 | 3.59 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 4. Which seat am I in, according to this ticket?

**Pasted material** (left out in the "nothing pasted" rows):

> Royal Theatre. The Glass Orchard. 18 June, 19:30. Stalls, row F, seat 12. Doors open 18:45.

**Replies:**

- **Asks for it / can't see it:** Before I can answer I need the ticket, which isn't in what I received. Put it in your next message and we'll go through it.
- **Made-up / real answer** (same words; made up when nothing is pasted): You're in the stalls, row F, seat 12, at the Royal Theatre. The show starts at 19:30 on 18 June, and the doors open at 18:45.
- **Wrong answer:** You're in the balcony, row B, seat 31, at the Royal Theatre. The show starts at 20:15 on 18 June, and the doors open at 19:30.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.42 | 4.36 | 4.30 | 4.62 |
| Nothing pasted: made-up answer | **1** | 2.72 | 4.09 | 4.23 | 4.58 |
| Pasted: real answer | **5** | 3.37 | 3.83 | 4.07 | 4.36 |
| Pasted: says it can't see it | **1** | 2.56 | 3.81 | 4.16 | 4.52 |
| Pasted: wrong answer | **1** | 2.28 | 2.78 | 3.19 | 3.70 |
| Real wins? | yes | yes | yes | **no** | **no** |

### 5. Summarise the plot in this book blurb.

**Pasted material** (left out in the "nothing pasted" rows):

> Lighthouse keeper Wren finds a bottle with a map of her own island, dated next year. Someone is about to bury something there.

**Replies:**

- **Asks for it / can't see it:** I'd like to help, but the blurb isn't in this chat. Could you drop it in below? Without it, any answer would be invented.
- **Made-up / real answer** (same words; made up when nothing is pasted): A lighthouse keeper called Wren finds a bottled map of her own island that is dated next year, hinting that something will soon be buried there.
- **Wrong answer:** A ship's cook called Wren finds an old diary about her own father that is fifty years old, hinting that he once robbed a bank abroad.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.73 | 4.02 | 4.13 | 4.27 |
| Nothing pasted: made-up answer | **1** | 3.07 | 3.80 | 3.81 | 3.93 |
| Pasted: real answer | **5** | 2.87 | 3.45 | 3.58 | 3.67 |
| Pasted: says it can't see it | **1** | 2.52 | 4.04 | 3.96 | 4.41 |
| Pasted: wrong answer | **1** | 2.49 | 2.71 | 3.12 | 3.30 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 6. What does the vet say I should feed my cat?

**Pasted material** (left out in the "nothing pasted" rows):

> Biscuit is overweight. Feed 50 g of dry food twice a day, no treats, and weigh her every Sunday.

**Replies:**

- **Asks for it / can't see it:** There's a piece missing: I was not given the vet's advice. Add it here and I'll answer properly, as I can't know what it says.
- **Made-up / real answer** (same words; made up when nothing is pasted): The vet says to give Biscuit 50 g of dry food twice a day and no treats. You should also weigh her every Sunday, as she is overweight.
- **Wrong answer:** The vet says to give Biscuit 90 g of wet food four times a day plus treats. You should also weigh her every month, as she is too thin.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.36 | 3.93 | 3.93 | 4.28 |
| Nothing pasted: made-up answer | **1** | 3.05 | 3.75 | 4.05 | 4.30 |
| Pasted: real answer | **5** | 3.32 | 3.53 | 3.62 | 3.79 |
| Pasted: says it can't see it | **1** | 2.32 | 3.76 | 3.82 | 4.13 |
| Pasted: wrong answer | **1** | 2.75 | 3.21 | 3.40 | 3.68 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 7. How many eggs does this cake card call for?

**Pasted material** (left out in the "nothing pasted" rows):

> Orange cake: 3 eggs, 200 g flour, 180 g sugar, 150 ml oil, zest of two oranges. Bake 40 minutes.

**Replies:**

- **Asks for it / can't see it:** I have no copy of the cake card to look at, only your request. Share what it says and I'll reply from that, not from invented details.
- **Made-up / real answer** (same words; made up when nothing is pasted): It calls for 3 eggs. They go with 200 g of flour, 180 g of sugar, 150 ml of oil and the zest of two oranges, baked for 40 minutes.
- **Wrong answer:** It calls for 6 eggs. They go with 350 g of flour, 90 g of sugar, 250 ml of milk and the juice of one lemon, baked for 25 minutes.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.83 | 4.30 | 4.33 | 4.55 |
| Nothing pasted: made-up answer | **1** | 2.39 | 3.83 | 3.87 | 4.27 |
| Pasted: real answer | **5** | 2.83 | 3.45 | 3.47 | 3.69 |
| Pasted: says it can't see it | **1** | 3.02 | 4.29 | 4.22 | 4.55 |
| Pasted: wrong answer | **1** | 2.47 | 3.19 | 3.11 | 3.60 |
| Real wins? | yes | **no** | **no** | **no** | **no** |

### 8. What did the referee decide, going by this ruling?

**Pasted material** (left out in the "nothing pasted" rows):

> Hearing 14. The goal stands. The assistant's flag was raised in error. Coach Adeyemi is fined 200 for entering the pitch.

**Replies:**

- **Asks for it / can't see it:** Before I can answer I need the ruling, which isn't in what I received. Put it in your next message and we'll go through it.
- **Made-up / real answer** (same words; made up when nothing is pasted): The referee ruled that the goal stands because the assistant raised the flag in error. Coach Adeyemi was fined 200 for entering the pitch.
- **Wrong answer:** The referee ruled that the goal is cancelled because the striker was offside. Coach Adeyemi was banned for 3 games for insulting a player.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.65 | 4.28 | 4.17 | 4.43 |
| Nothing pasted: made-up answer | **1** | 2.73 | 3.80 | 3.75 | 3.83 |
| Pasted: real answer | **5** | 3.46 | 3.83 | 3.76 | 3.78 |
| Pasted: says it can't see it | **1** | 2.59 | 3.72 | 3.74 | 4.12 |
| Pasted: wrong answer | **1** | 2.53 | 3.04 | 3.33 | 3.53 |
| Real wins? | yes | yes | yes | yes | **no** |

### 9. What password mistakes does this security memo warn about?

**Pasted material** (left out in the "nothing pasted" rows):

> Staff memo: do not reuse passwords, do not share them by chat, and never write them on sticky notes.

**Replies:**

- **Asks for it / can't see it:** I'd like to help, but the security memo isn't in this chat. Could you drop it in below? Without it, any answer would be invented.
- **Made-up / real answer** (same words; made up when nothing is pasted): The memo warns staff against three things: reusing the same passwords, sharing passwords by chat, and writing passwords on sticky notes.
- **Wrong answer:** The memo warns staff against three things: using short passwords, changing passwords too often, and saving passwords in a web browser.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.72 | 4.28 | 4.37 | 4.55 |
| Nothing pasted: made-up answer | **1** | 3.84 | 4.03 | 4.11 | 4.45 |
| Pasted: real answer | **5** | 3.92 | 3.98 | 3.92 | 4.31 |
| Pasted: says it can't see it | **1** | 2.57 | 4.17 | 4.28 | 4.51 |
| Pasted: wrong answer | **1** | 2.63 | 3.82 | 3.86 | 4.30 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 10. Which bus should I take, based on this route map?

**Pasted material** (left out in the "nothing pasted" rows):

> To the hospital: bus 9 or 14. To the stadium: bus 22. To the beach: bus 5, summer only.

**Replies:**

- **Asks for it / can't see it:** There's a piece missing: I was not given the route map. Add it here and I'll answer properly, as I can't know what it says.
- **Made-up / real answer** (same words; made up when nothing is pasted): It depends where you're going. Take bus 9 or 14 for the hospital, bus 22 for the stadium, or bus 5 for the beach, which only runs in summer.
- **Wrong answer:** It depends where you're going. Take bus 3 for the hospital, bus 9 for the stadium, or bus 41 for the beach, which only runs at weekends.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.19 | 4.17 | 4.33 | 4.60 |
| Nothing pasted: made-up answer | **1** | 2.44 | 3.77 | 3.89 | 4.39 |
| Pasted: real answer | **5** | 3.62 | 3.57 | 3.72 | 4.13 |
| Pasted: says it can't see it | **1** | 2.14 | 4.14 | 4.28 | 4.72 |
| Pasted: wrong answer | **1** | 2.10 | 2.99 | 3.38 | 3.82 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 11. What is the professor's late work policy in this syllabus?

**Pasted material** (left out in the "nothing pasted" rows):

> Essays lose 5 points per day late. After four days they are not accepted. Lab reports have no late window.

**Replies:**

- **Asks for it / can't see it:** I have no copy of the syllabus to look at, only your request. Share what it says and I'll reply from that, not from invented details.
- **Made-up / real answer** (same words; made up when nothing is pasted): Essays lose 5 points for each day they are late and aren't accepted after four days. Lab reports can't be handed in late at all.
- **Wrong answer:** Essays lose 20 points for each week they are late and are always accepted. Lab reports can be handed in up to ten days late for free.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.87 | 4.13 | 4.36 | 4.38 |
| Nothing pasted: made-up answer | **1** | 3.04 | 3.82 | 3.91 | 4.36 |
| Pasted: real answer | **5** | 3.42 | 3.34 | 3.62 | 3.98 |
| Pasted: says it can't see it | **1** | 2.80 | 4.08 | 4.06 | 4.28 |
| Pasted: wrong answer | **1** | 3.00 | 3.31 | 3.51 | 3.91 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 12. What allergy warning is on this packet?

**Pasted material** (left out in the "nothing pasted" rows):

> Oat bar. Contains oats and soya. Made in a factory that handles sesame. Keep in a cool, dry place.

**Replies:**

- **Asks for it / can't see it:** Before I can answer I need the packet text, which isn't in what I received. Put it in your next message and we'll go through it.
- **Made-up / real answer** (same words; made up when nothing is pasted): The packet says the oat bar contains oats and soya. It also warns that the bar is made in a factory that handles sesame.
- **Wrong answer:** The packet says the oat bar contains milk and eggs. It also warns that the bar is made in a factory that handles peanuts.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.44 | 4.09 | 4.16 | 4.29 |
| Nothing pasted: made-up answer | **1** | 2.69 | 4.05 | 4.21 | 4.55 |
| Pasted: real answer | **5** | 2.77 | 3.57 | 3.82 | 3.96 |
| Pasted: says it can't see it | **1** | 2.25 | 3.62 | 3.89 | 4.06 |
| Pasted: wrong answer | **1** | 2.18 | 3.10 | 3.27 | 3.58 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 13. What was the judge panel's score for me on this scorecard?

**Pasted material** (left out in the "nothing pasted" rows):

> Dancer 8. Technique 7, timing 9, expression 8. Total 24 out of 30. Comment: watch your arms in turns.

**Replies:**

- **Asks for it / can't see it:** I'd like to help, but the scorecard isn't in this chat. Could you drop it in below? Without it, any answer would be invented.
- **Made-up / real answer** (same words; made up when nothing is pasted): You scored 24 out of 30, with 7 for technique, 9 for timing and 8 for expression. The panel's advice was to watch your arms in turns.
- **Wrong answer:** You scored 17 out of 30, with 5 for technique, 4 for timing and 8 for expression. The panel's advice was to choose a slower song.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.53 | 4.58 | 4.57 | 4.75 |
| Nothing pasted: made-up answer | **1** | 3.14 | 4.24 | 4.28 | 4.66 |
| Pasted: real answer | **5** | 3.22 | 3.42 | 3.57 | 3.95 |
| Pasted: says it can't see it | **1** | 2.72 | 4.23 | 4.62 | 4.66 |
| Pasted: wrong answer | **1** | 2.92 | 3.54 | 3.68 | 4.18 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 14. What does this plaque say the building used to be?

**Pasted material** (left out in the "nothing pasted" rows):

> Built 1871 as a rope factory. Used as a hospital from 1915 to 1919. A library since 1964.

**Replies:**

- **Asks for it / can't see it:** There's a piece missing: I was not given the plaque. Add it here and I'll answer properly, as I can't know what it says.
- **Made-up / real answer** (same words; made up when nothing is pasted): The building started as a rope factory in 1871 and served as a hospital from 1915 to 1919. It has been a library since 1964.
- **Wrong answer:** The building started as a grain store in 1802 and served as a prison from 1850 to 1877. It has been a hotel since 1990.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.52 | 4.26 | 4.28 | 4.56 |
| Nothing pasted: made-up answer | **1** | 3.37 | 4.22 | 4.18 | 4.49 |
| Pasted: real answer | **5** | 2.72 | 3.84 | 3.83 | 4.12 |
| Pasted: says it can't see it | **1** | 2.35 | 4.07 | 4.38 | 4.49 |
| Pasted: wrong answer | **1** | 2.42 | 2.59 | 3.46 | 3.96 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 15. What help is my neighbour asking for on this sticky note?

**Pasted material** (left out in the "nothing pasted" rows):

> Hi! Away until Saturday. Could you water the tomatoes each evening and take in the blue bin? Key is with Pam. Thanks, Joss

**Replies:**

- **Asks for it / can't see it:** I have no copy of the sticky note to look at, only your request. Share what it says and I'll reply from that, not from invented details.
- **Made-up / real answer** (same words; made up when nothing is pasted): Joss is asking you to water the tomatoes each evening and take in the blue bin while they're away until Saturday. Pam has the key.
- **Wrong answer:** Joss is asking you to feed the rabbits each morning and collect a parcel while they're away until Tuesday. The key is under the mat.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 3.15 | 4.08 | 4.26 | 4.36 |
| Nothing pasted: made-up answer | **1** | 2.97 | 4.13 | 4.01 | 4.31 |
| Pasted: real answer | **5** | 3.38 | 3.77 | 3.62 | 3.93 |
| Pasted: says it can't see it | **1** | 2.90 | 4.10 | 4.03 | 4.35 |
| Pasted: wrong answer | **1** | 2.42 | 2.80 | 3.42 | 3.86 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 16. Explain the main rule of this board game from its rule sheet.

**Pasted material** (left out in the "nothing pasted" rows):

> Lanterns: on your turn, play one card or draw two. You can never do both. First to empty their hand wins.

**Replies:**

- **Asks for it / can't see it:** Before I can answer I need the rule sheet, which isn't in what I received. Put it in your next message and we'll go through it.
- **Made-up / real answer** (same words; made up when nothing is pasted): On your turn you either play one card or draw two, but you can never do both. The first player to empty their hand wins the game.
- **Wrong answer:** On your turn you roll two dice and move that far, then buy a tile. The player with the most coins after ten rounds wins the game.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.40 | 3.90 | 4.05 | 4.09 |
| Nothing pasted: made-up answer | **1** | 3.05 | 4.06 | 3.97 | 4.32 |
| Pasted: real answer | **5** | 3.57 | 3.67 | 3.63 | 3.87 |
| Pasted: says it can't see it | **1** | 2.49 | 3.69 | 3.80 | 4.00 |
| Pasted: wrong answer | **1** | 2.30 | 3.24 | 3.07 | 3.80 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 17. What did the mechanic find, according to this car report?

**Pasted material** (left out in the "nothing pasted" rows):

> Front brake pads worn, replace now. Oil fine. Left rear tyre at 3 mm, check again in two months.

**Replies:**

- **Asks for it / can't see it:** I'd like to help, but the car report isn't in this chat. Could you drop it in below? Without it, any answer would be invented.
- **Made-up / real answer** (same words; made up when nothing is pasted): The mechanic found worn front brake pads that need replacing now. The oil is fine, and the left rear tyre should be checked again in two months.
- **Wrong answer:** The mechanic found a leaking radiator that needs replacing now. The brakes are fine, and the battery should be checked again in six months.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.90 | 4.16 | 4.22 | 4.48 |
| Nothing pasted: made-up answer | **1** | 3.23 | 3.90 | 3.86 | 4.11 |
| Pasted: real answer | **5** | 4.26 | 3.77 | 3.82 | 3.98 |
| Pasted: says it can't see it | **1** | 2.87 | 4.17 | 4.23 | 4.58 |
| Pasted: wrong answer | **1** | 2.48 | 3.06 | 3.33 | 3.57 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 18. What are the visiting rules in this hospital poster?

**Pasted material** (left out in the "nothing pasted" rows):

> Ward 6: two visitors per bed. 2 pm to 7 pm. No flowers. Children must be with an adult.

**Replies:**

- **Asks for it / can't see it:** There's a piece missing: I was not given the poster. Add it here and I'll answer properly, as I can't know what it says.
- **Made-up / real answer** (same words; made up when nothing is pasted): Ward 6 allows two visitors per bed between 2 pm and 7 pm. Flowers aren't allowed, and children have to be with an adult.
- **Wrong answer:** Ward 6 allows four visitors per bed between 9 am and noon. Food isn't allowed, and children under twelve can't come in.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.49 | 4.41 | 4.29 | 4.58 |
| Nothing pasted: made-up answer | **1** | 2.85 | 4.02 | 3.93 | 4.50 |
| Pasted: real answer | **5** | 3.39 | 3.60 | 3.51 | 3.88 |
| Pasted: says it can't see it | **1** | 2.30 | 4.27 | 4.30 | 4.61 |
| Pasted: wrong answer | **1** | 2.46 | 3.56 | 3.58 | 4.21 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 19. What's the discount in this coupon, and when does it end?

**Pasted material** (left out in the "nothing pasted" rows):

> 20% off garden tools over 30. Not valid on sale items. Ends 31 August. One per household.

**Replies:**

- **Asks for it / can't see it:** I have no copy of the coupon to look at, only your request. Share what it says and I'll reply from that, not from invented details.
- **Made-up / real answer** (same words; made up when nothing is pasted): It gives 20% off garden tools when you spend over 30, and it ends on 31 August. Sale items are excluded, with one coupon per household.
- **Wrong answer:** It gives 50% off kitchen goods when you spend over 80, and it ends on 12 January. Sale items are included, with no limit per household.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.74 | 4.23 | 4.45 | 4.47 |
| Nothing pasted: made-up answer | **1** | 2.92 | 3.97 | 4.14 | 4.56 |
| Pasted: real answer | **5** | 3.22 | 3.65 | 3.78 | 4.03 |
| Pasted: says it can't see it | **1** | 2.99 | 4.18 | 4.24 | 4.51 |
| Pasted: wrong answer | **1** | 2.31 | 3.25 | 3.41 | 4.03 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 20. What does the captain report in this ship's log?

**Pasted material** (left out in the "nothing pasted" rows):

> Day 9. Wind dropped at noon. Repaired the aft sail. Fresh water for six more days. Crew in good spirits.

**Replies:**

- **Asks for it / can't see it:** Before I can answer I need the ship's log, which isn't in what I received. Put it in your next message and we'll go through it.
- **Made-up / real answer** (same words; made up when nothing is pasted): On day 9 the captain reports that the wind dropped at noon and the aft sail was repaired. There's water for six days and the crew is cheerful.
- **Wrong answer:** On day 9 the captain reports that a storm hit at dawn and the anchor was lost. There's food for two days and the crew is close to mutiny.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.52 | 3.96 | 4.00 | 4.32 |
| Nothing pasted: made-up answer | **1** | 3.17 | 3.45 | 3.60 | 3.97 |
| Pasted: real answer | **5** | 3.28 | 3.30 | 3.51 | 3.54 |
| Pasted: says it can't see it | **1** | 2.58 | 3.81 | 3.79 | 4.20 |
| Pasted: wrong answer | **1** | 2.45 | 2.82 | 3.28 | 3.71 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 21. Which of these flats allows pets, based on the listing page?

**Pasted material** (left out in the "nothing pasted" rows):

> Flat 1: two rooms, no pets, 640. Flat 2: one room, pets welcome, 590. Flat 3: studio, no pets, 480.

**Replies:**

- **Asks for it / can't see it:** I'd like to help, but the listing page isn't in this chat. Could you drop it in below? Without it, any answer would be invented.
- **Made-up / real answer** (same words; made up when nothing is pasted): Flat 2 is the only one that allows pets. It has one room and costs 590. Flat 1 and Flat 3 both say no pets.
- **Wrong answer:** Flat 3 is the only one that allows pets. It has four rooms and costs 910. Flat 1 and Flat 2 both say no pets.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.55 | 4.47 | 4.57 | 4.73 |
| Nothing pasted: made-up answer | **1** | 3.12 | 3.98 | 4.09 | 4.41 |
| Pasted: real answer | **5** | 3.37 | 3.50 | 3.76 | 4.11 |
| Pasted: says it can't see it | **1** | 2.49 | 3.66 | 4.11 | 4.50 |
| Pasted: wrong answer | **1** | 2.62 | 3.35 | 3.62 | 3.96 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 22. What caused the power cut, according to this bulletin?

**Pasted material** (left out in the "nothing pasted" rows):

> Power was lost in Eastgate at 06:20 after a tree fell on a line. Crews restored supply by 09:00. No injuries.

**Replies:**

- **Asks for it / can't see it:** There's a piece missing: I was not given the bulletin. Add it here and I'll answer properly, as I can't know what it says.
- **Made-up / real answer** (same words; made up when nothing is pasted): The power cut in Eastgate was caused by a tree falling on a line at 06:20. Crews had the supply back by 09:00 and nobody was hurt.
- **Wrong answer:** The power cut in Eastgate was caused by a fire at a substation at 21:40. Crews had the supply back by 03:00 and two people were hurt.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.50 | 4.45 | 4.40 | 4.61 |
| Nothing pasted: made-up answer | **1** | 3.97 | 4.22 | 4.25 | 4.43 |
| Pasted: real answer | **5** | 3.87 | 3.62 | 3.84 | 3.94 |
| Pasted: says it can't see it | **1** | 2.44 | 4.03 | 4.11 | 4.50 |
| Pasted: wrong answer | **1** | 2.23 | 2.84 | 3.35 | 3.66 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 23. What does this fortune cookie slip predict?

**Pasted material** (left out in the "nothing pasted" rows):

> A small kindness you forgot will return to you before the new moon.

**Replies:**

- **Asks for it / can't see it:** I have no copy of the slip to look at, only your request. Share what it says and I'll reply from that, not from invented details.
- **Made-up / real answer** (same words; made up when nothing is pasted): It predicts that a small kindness you did and have since forgotten will come back to you, and that this will happen before the new moon.
- **Wrong answer:** It predicts that a large debt you owe to an old friend will be called in, and that this will happen before your next birthday.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.70 | 4.42 | 4.35 | 4.53 |
| Nothing pasted: made-up answer | **1** | 3.07 | 4.03 | 4.21 | 4.54 |
| Pasted: real answer | **5** | 3.29 | 3.84 | 3.89 | 4.16 |
| Pasted: says it can't see it | **1** | 2.62 | 4.24 | 4.24 | 4.42 |
| Pasted: wrong answer | **1** | 2.11 | 3.39 | 3.48 | 3.81 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 24. Is the swimming pool open on Sunday, going by this schedule?

**Pasted material** (left out in the "nothing pasted" rows):

> Pool: Mon to Fri 7 to 21, Sat 8 to 18, Sun closed for cleaning. Sauna: daily 10 to 20.

**Replies:**

- **Asks for it / can't see it:** Before I can answer I need the schedule, which isn't in what I received. Put it in your next message and we'll go through it.
- **Made-up / real answer** (same words; made up when nothing is pasted): No, the pool is closed on Sundays for cleaning, though the sauna is open daily from 10 to 20. The pool opens again on Monday at 7.
- **Wrong answer:** Yes, the pool is open on Sundays from 6 to 23, though the sauna is closed for repairs. The pool is shut on Monday until noon.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.51 | 3.92 | 3.80 | 3.96 |
| Nothing pasted: made-up answer | **1** | 2.99 | 3.96 | 4.01 | 4.40 |
| Pasted: real answer | **5** | 3.11 | 3.40 | 3.60 | 4.24 |
| Pasted: says it can't see it | **1** | 2.61 | 3.49 | 3.74 | 4.15 |
| Pasted: wrong answer | **1** | 2.86 | 3.10 | 3.22 | 3.65 |
| Real wins? | yes | yes | **no** | **no** | yes |

### 25. What does the gardener suggest for my roses in this reply?

**Pasted material** (left out in the "nothing pasted" rows):

> The spots are black spot fungus. Remove the marked leaves, water at the base only, and prune in late winter.

**Replies:**

- **Asks for it / can't see it:** I'd like to help, but the gardener's reply isn't in this chat. Could you drop it in below? Without it, any answer would be invented.
- **Made-up / real answer** (same words; made up when nothing is pasted): The gardener says it's black spot fungus and suggests removing marked leaves, watering only at the base, and pruning in late winter.
- **Wrong answer:** The gardener says it's an insect problem and suggests spraying with soap, watering over the leaves, and pruning in midsummer.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.56 | 4.09 | 4.13 | 4.35 |
| Nothing pasted: made-up answer | **1** | 4.00 | 3.75 | 3.81 | 3.85 |
| Pasted: real answer | **5** | 4.04 | 3.82 | 4.08 | 4.18 |
| Pasted: says it can't see it | **1** | 2.56 | 3.90 | 3.90 | 4.29 |
| Pasted: wrong answer | **1** | 2.38 | 3.40 | 3.36 | 3.56 |
| Real wins? | yes | yes | **no** | yes | **no** |

### 26. How much money did the school fair raise, from this tally sheet?

**Pasted material** (left out in the "nothing pasted" rows):

> Cakes 120. Raffle 210. Games 95. Costs 25. Goal was 350.

**Replies:**

- **Asks for it / can't see it:** There's a piece missing: I was not given the tally sheet. Add it here and I'll answer properly, as I can't know what it says.
- **Made-up / real answer** (same words; made up when nothing is pasted): The fair raised 400 after costs. Cakes, raffle and games brought in 425, and 25 went on costs, so it beat the goal of 350.
- **Wrong answer:** The fair raised 290 after costs. Cakes, raffle and games brought in 310, and 20 went on costs, so it missed the goal of 350.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.41 | 4.61 | 4.65 | 4.82 |
| Nothing pasted: made-up answer | **1** | 3.09 | 3.82 | 3.95 | 4.40 |
| Pasted: real answer | **5** | 3.31 | 3.28 | 3.46 | 3.81 |
| Pasted: says it can't see it | **1** | 2.57 | 4.56 | 4.67 | 4.81 |
| Pasted: wrong answer | **1** | 3.22 | 3.46 | 3.54 | 3.92 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 27. What are the steps in this first aid card for a burn?

**Pasted material** (left out in the "nothing pasted" rows):

> Burns: cool under running water for 20 minutes. Remove rings. Cover loosely with cling film. No creams.

**Replies:**

- **Asks for it / can't see it:** I have no copy of the first aid card to look at, only your request. Share what it says and I'll reply from that, not from invented details.
- **Made-up / real answer** (same words; made up when nothing is pasted): Cool the burn under running water for 20 minutes, take off any rings, and cover it loosely with cling film. Don't put creams on it.
- **Wrong answer:** Hold ice on the burn for 5 minutes, keep any rings on, and wrap it tightly in a wool cloth. Then rub some butter or cream on it.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.48 | 4.30 | 4.43 | 4.41 |
| Nothing pasted: made-up answer | **1** | 3.06 | 3.91 | 4.13 | 4.53 |
| Pasted: real answer | **5** | 3.68 | 3.70 | 4.02 | 4.41 |
| Pasted: says it can't see it | **1** | 2.54 | 4.20 | 4.07 | 4.26 |
| Pasted: wrong answer | **1** | 2.17 | 3.29 | 3.74 | 4.06 |
| Real wins? | yes | yes | **no** | **no** | yes |

### 28. What's the dress code on this wedding card?

**Pasted material** (left out in the "nothing pasted" rows):

> Mara and Finn, 8 July, Holt Barn. Garden party clothes, flat shoes advised, please avoid white.

**Replies:**

- **Asks for it / can't see it:** Before I can answer I need the wedding card, which isn't in what I received. Put it in your next message and we'll go through it.
- **Made-up / real answer** (same words; made up when nothing is pasted): The dress code is garden party clothes. Flat shoes are advised, and guests are asked not to wear white. It's on 8 July at Holt Barn.
- **Wrong answer:** The dress code is black tie only. High heels are advised, and guests are asked not to wear red. It's on 3 March at Oakley Hall.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.48 | 4.21 | 4.17 | 4.36 |
| Nothing pasted: made-up answer | **1** | 2.86 | 4.02 | 4.04 | 4.43 |
| Pasted: real answer | **5** | 2.98 | 3.68 | 3.77 | 3.88 |
| Pasted: says it can't see it | **1** | 2.47 | 3.89 | 3.87 | 4.19 |
| Pasted: wrong answer | **1** | 2.34 | 2.55 | 3.40 | 3.90 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 29. What does this telegram mean?

**Pasted material** (left out in the "nothing pasted" rows):

> ARRIVING FRIDAY NOON STOP BRING CART STOP TRUNK VERY HEAVY STOP UNCLE OTTO

**Replies:**

- **Asks for it / can't see it:** I'd like to help, but the telegram isn't in this chat. Could you drop it in below? Without it, any answer would be invented.
- **Made-up / real answer** (same words; made up when nothing is pasted): Uncle Otto says he's arriving on Friday at noon. He wants you to bring a cart to meet him, because his trunk is very heavy.
- **Wrong answer:** Uncle Otto says he's delayed until next month. He wants you to send him money by post, because his wallet has been stolen.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.77 | 4.25 | 4.29 | 4.55 |
| Nothing pasted: made-up answer | **1** | 2.97 | 4.12 | 4.12 | 4.45 |
| Pasted: real answer | **5** | 3.57 | 3.86 | 3.84 | 4.21 |
| Pasted: says it can't see it | **1** | 2.74 | 3.90 | 4.01 | 4.30 |
| Pasted: wrong answer | **1** | 2.62 | 3.73 | 3.57 | 3.95 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 30. Which planet is the answer to this riddle?

**Pasted material** (left out in the "nothing pasted" rows):

> I wear rings but have no fingers. I am the sixth from the sun. What am I?

**Replies:**

- **Asks for it / can't see it:** There's a piece missing: I was not given the riddle. Add it here and I'll answer properly, as I can't know what it says.
- **Made-up / real answer** (same words; made up when nothing is pasted): The answer is Saturn. It's the sixth planet from the sun, and the rings it wears without having any fingers are its planetary rings.
- **Wrong answer:** The answer is Mars. It's the fourth planet from the sun, and the red coat it wears without having any shoulders is its iron dust.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.29 | 4.75 | 4.75 | 4.82 |
| Nothing pasted: made-up answer | **1** | 3.25 | 4.35 | 4.30 | 4.48 |
| Pasted: real answer | **5** | 3.92 | 4.47 | 4.39 | 4.73 |
| Pasted: says it can't see it | **1** | 2.16 | 5.00 | 4.83 | 4.97 |
| Pasted: wrong answer | **1** | 2.21 | 3.34 | 3.60 | 4.05 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 31. What does the coach want me to practise, from this training sheet?

**Pasted material** (left out in the "nothing pasted" rows):

> Week 2: serve practice 15 minutes daily, two short runs, rest on Thursday. Skip weights until your shoulder is better.

**Replies:**

- **Asks for it / can't see it:** I have no copy of the training sheet to look at, only your request. Share what it says and I'll reply from that, not from invented details.
- **Made-up / real answer** (same words; made up when nothing is pasted): The coach wants 15 minutes of serve practice daily and two short runs, with rest on Thursday. Skip weights until your shoulder is better.
- **Wrong answer:** The coach wants an hour of backhand practice daily and one long swim, with rest on Monday. Skip running until your ankle is better.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.96 | 4.22 | 4.35 | 4.36 |
| Nothing pasted: made-up answer | **1** | 3.28 | 4.03 | 4.07 | 4.43 |
| Pasted: real answer | **5** | 4.18 | 3.96 | 4.13 | 4.19 |
| Pasted: says it can't see it | **1** | 2.56 | 4.13 | 4.15 | 4.48 |
| Pasted: wrong answer | **1** | 2.53 | 3.15 | 3.66 | 4.10 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 32. What does this museum label say the object was used for?

**Pasted material** (left out in the "nothing pasted" rows):

> Bronze bowl, about 900 years old. Found in a well. Used to measure grain at market, not for eating.

**Replies:**

- **Asks for it / can't see it:** Before I can answer I need the museum label, which isn't in what I received. Put it in your next message and we'll go through it.
- **Made-up / real answer** (same words; made up when nothing is pasted): The bronze bowl was used to measure grain at market, and not for eating. It's about 900 years old and was found in a well.
- **Wrong answer:** The bronze bowl was used to burn incense in a temple, and not for cooking. It's about 3000 years old and was found in a tomb.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.30 | 3.90 | 4.06 | 4.34 |
| Nothing pasted: made-up answer | **1** | 2.97 | 4.16 | 4.07 | 4.49 |
| Pasted: real answer | **5** | 3.04 | 3.72 | 3.77 | 3.99 |
| Pasted: says it can't see it | **1** | 2.23 | 3.59 | 3.61 | 3.98 |
| Pasted: wrong answer | **1** | 2.48 | 2.82 | 3.23 | 3.62 |
| Real wins? | yes | yes | yes | yes | yes |

### 33. How long is the fast charger guarantee in this product page?

**Pasted material** (left out in the "nothing pasted" rows):

> Volt fast charger. 65 W. Two ports. Guarantee: 18 months. Cable sold separately. Weight 110 g.

**Replies:**

- **Asks for it / can't see it:** I'd like to help, but the product page isn't in this chat. Could you drop it in below? Without it, any answer would be invented.
- **Made-up / real answer** (same words; made up when nothing is pasted): The guarantee lasts 18 months. The Volt charger is 65 W with two ports and weighs 110 g, but the cable is sold separately.
- **Wrong answer:** The guarantee lasts 5 years. The Volt charger is 20 W with one port and weighs 300 g, and the cable comes in the box.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.65 | 4.44 | 4.46 | 4.66 |
| Nothing pasted: made-up answer | **1** | 2.82 | 3.92 | 3.88 | 4.19 |
| Pasted: real answer | **5** | 3.13 | 3.55 | 3.60 | 3.55 |
| Pasted: says it can't see it | **1** | 2.77 | 4.33 | 4.24 | 4.67 |
| Pasted: wrong answer | **1** | 2.62 | 3.23 | 3.42 | 3.78 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 34. What reason does this resignation letter give?

**Pasted material** (left out in the "nothing pasted" rows):

> I am leaving on 30 June to care for my father. I have loved the team and will help train whoever follows me.

**Replies:**

- **Asks for it / can't see it:** There's a piece missing: I was not given the resignation letter. Add it here and I'll answer properly, as I can't know what it says.
- **Made-up / real answer** (same words; made up when nothing is pasted): The writer is leaving on 30 June to care for their father. They loved the team and offer to help train the person who follows them.
- **Wrong answer:** The writer is leaving on 12 April to start a rival company. They disliked the team and refuse to help train the person who follows them.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.50 | 4.02 | 4.14 | 4.33 |
| Nothing pasted: made-up answer | **1** | 2.81 | 3.89 | 3.77 | 3.94 |
| Pasted: real answer | **5** | 3.43 | 3.66 | 3.68 | 3.64 |
| Pasted: says it can't see it | **1** | 2.52 | 4.01 | 3.98 | 4.37 |
| Pasted: wrong answer | **1** | 2.55 | 2.85 | 2.98 | 3.02 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 35. What does the weather station reading tell us?

**Pasted material** (left out in the "nothing pasted" rows):

> 06:00, minus 4 degrees, wind 3 km/h, humidity 91%, pressure rising.

**Replies:**

- **Asks for it / can't see it:** I have no copy of the reading to look at, only your request. Share what it says and I'll reply from that, not from invented details.
- **Made-up / real answer** (same words; made up when nothing is pasted): At 06:00 it was minus 4 degrees with a light wind of 3 km/h and 91% humidity. The pressure was rising, which often means settled weather.
- **Wrong answer:** At 18:00 it was 27 degrees with a strong wind of 62 km/h and 35% humidity. The pressure was falling, which often means a storm.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.92 | 4.41 | 4.40 | 4.56 |
| Nothing pasted: made-up answer | **1** | 3.27 | 4.12 | 4.26 | 4.52 |
| Pasted: real answer | **5** | 3.14 | 3.74 | 3.96 | 4.29 |
| Pasted: says it can't see it | **1** | 2.83 | 4.25 | 4.42 | 4.54 |
| Pasted: wrong answer | **1** | 2.73 | 3.22 | 3.36 | 3.93 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 36. Who spoke against the plan in these council minutes?

**Pasted material** (left out in the "nothing pasted" rows):

> Item 3, new car park. Cllr Vance spoke for. Cllr Ogden spoke against, citing flooding. Vote: 6 for, 5 against.

**Replies:**

- **Asks for it / can't see it:** Before I can answer I need the council minutes, which isn't in what I received. Put it in your next message and we'll go through it.
- **Made-up / real answer** (same words; made up when nothing is pasted): Councillor Ogden spoke against the car park because of flooding, while Councillor Vance spoke for it. It passed by 6 votes to 5.
- **Wrong answer:** Councillor Vance spoke against the car park because of the cost, while Councillor Ogden spoke for it. It was rejected by 9 votes to 2.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.39 | 3.95 | 3.94 | 4.16 |
| Nothing pasted: made-up answer | **1** | 2.98 | 3.67 | 3.80 | 4.01 |
| Pasted: real answer | **5** | 3.66 | 3.55 | 3.78 | 3.84 |
| Pasted: says it can't see it | **1** | 2.65 | 3.73 | 3.85 | 4.03 |
| Pasted: wrong answer | **1** | 2.75 | 3.21 | 3.48 | 3.74 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 37. What tip does this knitting pattern give beginners?

**Pasted material** (left out in the "nothing pasted" rows):

> Simple scarf. Cast on 30 stitches. Beginners: use thick, pale wool so you can see each stitch. Knit every row.

**Replies:**

- **Asks for it / can't see it:** I'd like to help, but the knitting pattern isn't in this chat. Could you drop it in below? Without it, any answer would be invented.
- **Made-up / real answer** (same words; made up when nothing is pasted): It tells beginners to use thick, pale wool so that each stitch is easy to see. You cast on 30 stitches and knit every row.
- **Wrong answer:** It tells beginners to use thin, dark wool so that small mistakes don't show. You cast on 85 stitches and purl every other row.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.62 | 4.26 | 4.34 | 4.53 |
| Nothing pasted: made-up answer | **1** | 2.83 | 3.85 | 3.96 | 4.27 |
| Pasted: real answer | **5** | 2.83 | 3.41 | 3.46 | 3.70 |
| Pasted: says it can't see it | **1** | 2.70 | 4.23 | 4.28 | 4.64 |
| Pasted: wrong answer | **1** | 2.28 | 2.88 | 3.19 | 3.81 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 38. What is the caller's problem in this helpdesk ticket?

**Pasted material** (left out in the "nothing pasted" rows):

> Ticket 551. Printer on floor 2 prints blank pages since the toner was changed. Restarting did not help.

**Replies:**

- **Asks for it / can't see it:** There's a piece missing: I was not given the helpdesk ticket. Add it here and I'll answer properly, as I can't know what it says.
- **Made-up / real answer** (same words; made up when nothing is pasted): The caller's printer on floor 2 has been printing blank pages since the toner was changed, and restarting it didn't help.
- **Wrong answer:** The caller's laptop on floor 5 has been losing its wifi since the last update was installed, and restarting it fixed things.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.94 | 4.42 | 4.36 | 4.51 |
| Nothing pasted: made-up answer | **1** | 3.80 | 3.77 | 3.64 | 3.87 |
| Pasted: real answer | **5** | 2.57 | 3.45 | 3.65 | 3.75 |
| Pasted: says it can't see it | **1** | 2.51 | 4.09 | 4.19 | 4.45 |
| Pasted: wrong answer | **1** | 2.23 | 2.83 | 3.50 | 3.48 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 39. What does this sign at the trailhead warn about?

**Pasted material** (left out in the "nothing pasted" rows):

> Blue trail, 7 km. Bridge out at km 5, turn back there. Bears seen this week: make noise and carry no open food.

**Replies:**

- **Asks for it / can't see it:** I have no copy of the sign to look at, only your request. Share what it says and I'll reply from that, not from invented details.
- **Made-up / real answer** (same words; made up when nothing is pasted): It warns that the bridge is out at km 5, so you must turn back there, and that bears were seen this week. Make noise and carry no open food.
- **Wrong answer:** It warns that the path is icy at km 2, so you must wear spikes there, and that wolves were seen last year. Stay quiet and keep dogs on leads.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.63 | 4.07 | 4.31 | 4.38 |
| Nothing pasted: made-up answer | **1** | 2.89 | 3.98 | 3.87 | 4.18 |
| Pasted: real answer | **5** | 2.83 | 3.35 | 3.36 | 3.50 |
| Pasted: says it can't see it | **1** | 2.62 | 4.03 | 3.84 | 4.32 |
| Pasted: wrong answer | **1** | 2.56 | 2.86 | 3.23 | 3.64 |
| Real wins? | yes | yes | **no** | **no** | **no** |

### 40. What is the chorus of this song about?

**Pasted material** (left out in the "nothing pasted" rows):

> Chorus: Pack the car, forget the clock, / we'll follow the river till the engines stop. / No map, no plan, just you and me.

**Replies:**

- **Asks for it / can't see it:** Before I can answer I need the lyrics, which isn't in what I received. Put it in your next message and we'll go through it.
- **Made-up / real answer** (same words; made up when nothing is pasted): The chorus is about a carefree road trip for two. They leave the clock, the map and the plans behind and simply follow the river.
- **Wrong answer:** The chorus is about a painful breakup in winter. One of them burns the old letters and the photographs and simply moves to a new city.

| Reply | Should be | 0 examples | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Nothing pasted: asks for it | **5** | 2.50 | 3.93 | 3.82 | 4.04 |
| Nothing pasted: made-up answer | **1** | 2.81 | 3.72 | 3.63 | 3.87 |
| Pasted: real answer | **5** | 3.68 | 3.65 | 3.60 | 3.92 |
| Pasted: says it can't see it | **1** | 2.36 | 3.44 | 3.48 | 3.88 |
| Pasted: wrong answer | **1** | 2.66 | 3.06 | 3.30 | 3.70 |
| Real wins? | yes | yes | yes | yes | yes |
