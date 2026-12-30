# Lab 0 observations

Name:

Answer each question in a few sentences, under its heading. Paste output where it helps (a trace summary line, a wrong answer), but keep it short.

## Part 1 — What the model actually sees

### 1. `strawberry` shows up three ways: in a sentence, in quotes and in capitals. How is each one split? How many tokens does your own full name take?


### 2. The model gets the token IDs, not the letters. Why would that make it hard to count the r's in `strawberry`?


### 3. How is `$20,440.00` split up? What does that suggest about asking a language model to do arithmetic?


### 4. What is the "fixed cost" of every agent step, and where does it come from?


### Letter counts

Count the letters yourself first, on paper. Then ask the model and write down all three answers.

| Word or sentence | Letter | Your count | Answer 1 | Answer 2 | Answer 3 |
|---|---|---|---|---|---|
| strawberry | r |  |  |  |  |
| nevertheless | e |  |  |  |  |
| your full name |  |  |  |  |  |
| a sentence you make up |  |  |  |  |  |

### 5. Where was the model right, and where was it wrong? Check the letters it wrote out, not only the final number. When it was wrong, how did it sound?


### 6. Did the three answers agree? What changed with `--temperature 0`, and with a value in between? What does that mean for a business process that needs the same answer every time?


## Part 2 — Read the agent loop, then run it

### 7. In one sentence each, what happens at the numbered comments 1, 2 and 3?

1.
2.
3.

### 8. Who counts the letters: the model or your Python code? What exactly does the model produce instead?


### 9. How does the loop decide it's finished? Name both ways it can stop.


### 10. What is in `messages` by the third step? Why does the whole list get sent to the model every time?


### 11. In `tools.py`, where does the model get its description of each tool? What would happen if a docstring were wrong?


### Agent runs

Run each question fresh. Copy the numbers from the `===` summary line at the end of each run.

| # | Model calls | Tool calls | Input tokens | Output tokens | Right answer? | What happened |
|---|---|---|---|---|---|---|
| A, no tools |  |  |  |  |  |  |
| B, no tools |  |  |  |  |  |  |
| A |  |  |  |  |  |  |
| B |  |  |  |  |  |  |
| C |  |  |  |  |  |  |
| D |  |  |  |  |  |  |
| E |  |  |  |  |  |  |
| F |  |  |  |  |  |  |

### 12. Compare A and B with and without tools: the answers, the output tokens and the time. What did the tools change? What did the model still have to get right?


### 13. In one of your runs with tools, compare the tokens in at step 1 and step 2. Where did the extra ones come from? What would happen to the total over a 20-step task?


### 14. In C, which parts of the answer came from a tool, and which did the model supply itself? In D and E, did the agent say honestly that it couldn't do the job, work around it, or make something up?


### 15. `"strawberry".count("r")` is one line of Python. What does the model add? When would you leave it out and just write the code?


## Part 3 — The same agent in LangChain

### 16. Where did the loop go? Point to the line that replaced your 1-2-3 loop.


### 17. LangChain formats tool errors differently from your loop. Find one difference. What other decisions might a framework be making for you that you can't see?


## Part 4 — Build the Scrabble tool

### 18. Paste the trace summary for D before and after. What changed in the agent's behavior, apart from it now having the answer? Then the two-tool question: was the score right, and where did it come from?

Before:

After:


### 19. Call your tool with `quiz!` and with `café`. What comes back? If you were the model, would you know what to do next? What did you change?


## Part 5 — Experiments

### 20. For each experiment you ran: what you changed, what you expected, what happened.

**Experiment:**
- Changed:
- Expected:
- Happened:

**Experiment:**
- Changed:
- Expected:
- Happened:

### 21. After today, what is an agent? Use the words *model*, *tool* and *loop*.

