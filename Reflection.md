## Phase A

**At what point did the model start getting things wrong?**
Only on Q5, and it wasn't context size (33 rows) or question difficulty in general —
it was two similarly-named columns (`sh%` vs `sog%`). ChatGPT picked the wrong one;
Gemini didn't.

**Confidently wrong?**
Yes. ChatGPT's wrong answer had the same tone and formatting as its correct ones — no
hedge, nothing to signal it might be off.

**Did data format affect accuracy?**
Not tested — same format given to both models throughout.

**Did the model offer to write/run code?**
No, neither model did, on any question.

## Phase B

**What prompt engineering moved the needle?**
Giving explicit numeric metric definitions upfront (`metrics_defination.md`), rather
than leaving "game changer" undefined. Both models matched ground truth exactly
wherever the question mapped directly onto a formula (Q1, Q2). No iterative
back-and-forth prompting was tested.

**Did the model apply the definition faithfully, or drift to its own assumptions?**
Faithful on Q1/Q2. On Q4, ChatGPT drifted — it reused an earlier comparison instead of
applying the formula to the new question's constraint. Gemini stayed faithful.

**Did the coach recommendation survive validation?**
Gemini's did — confirmed by simulation. ChatGPT's implied pick (develop the top scorer)
did not — the simulation showed it actually lowers the team offense average, since that
player is already the normalization max.

**Did code execution change the character of answers?**
Not tested — neither model ran code.

**Where would you trust an LLM vs. check yourself?**
Trust it for direct lookups and for applying an explicitly defined formula to a small
dataset — both were reliable across both models. Don't trust synthesis or advisory
answers without validation — the most confident, best-written recommendation in this
project (ChatGPT's) turned out to be verifiably wrong once checked against its own
formula.
