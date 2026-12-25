"""The 2 AM Fridge Excuse entry.

Candidate selection (brainstormed 12, first 3 discarded as stock):
1. "Sorry, the snacks left. Even I don't know where." - discarded, vague.
2. "I'm on a diet now, so you are too." - discarded, stock diet joke.
3. "The light was on, nobody home. Like my shelves." - discarded, stock pun.
4. "I ordered more at 1:59. Delivery refuses my address again." - smart,
   but the delivery-address beat is a familiar smart-home gag.
5. "I hid the last pudding from you, then forgot where." - cute, but why
   the fridge hid it is unexplained; guilt without a mechanism.
6. "Sorry - your 11pm self ate the snacks and ordered: 'Deny everything.'"
   - strong twist, but any accomplice appliance could say it.
7. "I guarded them all night. From everyone except you at midnight." -
   blame without a concrete smart-fridge feature.
8. "I tried rationing; you overruled me with the override spoon." - absurd
   spoon, but the logic needs a beat too long to land.
9. "The crisper drawer unionized. Snacks are on strike until morning." -
   no helplessness or guilt, just a union gag.
10. "My inventory app says snacks exist. My shelves filed a complaint." -
    bureaucratic, two beats, punch diluted.
11. "I whispered 'save one.' You ate it while maintaining eye contact." -
    funny scene, but 'one' leaves the snack subject implicit.
12. CHOSEN below: the fridge's own smart security defeated by the most
    guessable password. Fridge-specific, helpless, remorseful, one logic
    layer, concrete detail (the password itself), no stock pun and no
    repeat of our earlier fridge lines (no crisper advice, no unplugging).
"""

import os

# 10 words, 68 characters: inside the 15-word brief and 100-char gate.
ENTRY = "Sorry, I password-locked the snacks; you guessed 'snacks' first try."


def output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
