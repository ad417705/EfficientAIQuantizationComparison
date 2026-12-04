"""Build the 300-prompt "long and hard" workload set (data/prompts_300_hard/prompts_300_hard.jsonl).

Same schema as data/prompts_100/prompts.jsonl ({"category", "task", "prompt", "answer", "id"}), so it
drops straight into scripts/03_run_prompts.py:

    python3 scripts/android/03_run_prompts.py --prompts data/prompts_300_hard/prompts_300_hard.jsonl \
        --n-predict 256 --ctx 4096

Five categories, 60 prompts each. Every answer is computed by this script (code answers
by actually running the program, logic puzzles by brute force), never typed by hand:
  math_multistep  long word problems with 8-14 events, distractor facts, % and halving
  long_context    1.5k-3k token shipping logs; needle lookup, count and filtered-sum questions
  code_trace      15-40 line Python programs (3 chained parts) -> "what does it print?"
  logic           7-10 person orderings with redundant clues, multi-step calendar
                  arithmetic, 4-person house/pet/drink deduction puzzles (unique solution)
  fewshot_hard    16-shot algorithmic tasks (binary, sorting, reversal, 4-digit addition,
                  vowel count, Caesar shift)

Prompts are completion style ("Q: ... A:") because the models are base models.
Answers start and end with a word character so the runner's \\b regex check works.
Deterministic: running it twice gives the same file.

    python3 data/prompts_300_hard/make_prompts_hard.py
"""
import contextlib
import io
import itertools
import json
import random
import re
from pathlib import Path

random.seed(20261127)

NAMES = ["Ana", "Ben", "Chen", "Dara", "Eli", "Fatima", "Goran", "Hana", "Ivan", "Joy",
         "Kofi", "Lena", "Mateo", "Nadia", "Omar", "Priya", "Quinn", "Rosa", "Sven", "Tariq"]
N_EACH = 60
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


# ===================================================================== math_multistep
SCENES = [  # (container, unit, opening sentence, add verbs, remove verbs)
    ("the bakery", "loaves of bread",
     "{n} runs a small bakery and starts Monday morning with {s} loaves of bread on the shelves.",
     ["bakes another {k} loaves", "receives a delivery of {k} loaves from a partner bakery"],
     ["sells {k} loaves", "donates {k} loaves to a shelter", "throws away {k} stale loaves"]),
    ("the account", "dollars",
     "{n} opens a savings account and deposits {s} dollars on the first day.",
     ["receives a paycheck deposit of {k} dollars", "receives a refund of {k} dollars"],
     ["pays out a bill of {k} dollars", "has {k} dollars withdrawn in cash",
      "is charged a fee of {k} dollars"]),
    ("the bus", "passengers",
     "A city bus driven by {n} leaves the depot with {s} passengers on board.",
     ["picks up {k} passengers at the next stop", "lets {k} passengers board at the station"],
     ["drops off {k} passengers", "has {k} passengers get off at the market"]),
    ("the library", "books",
     "The school library managed by {n} has {s} books on its shelves at the start of the term.",
     ["receives {k} donated books", "gets {k} newly purchased books"],
     ["lends out {k} books that are never returned", "discards {k} damaged books"]),
    ("the tank", "litres of water",
     "A water tank looked after by {n} holds {s} litres of water at sunrise.",
     ["is filled with {k} more litres from the well", "collects {k} litres of rain"],
     ["loses {k} litres to irrigation", "supplies {k} litres to the kitchen"]),
    ("the warehouse", "boxes",
     "{n} manages a warehouse that holds {s} boxes at the beginning of the week.",
     ["receives a truck with {k} boxes", "gets {k} boxes back from a returned order"],
     ["ships {k} boxes to customers", "sends {k} boxes to another branch"]),
]
DISTRACTORS = [
    "The weather that day was {k} degrees and cloudy.",
    "{n} had worked {k} shifts there that year.",
    "A nearby shop was offering {k} percent off unrelated items.",
    "The radio played {k} songs during the shift.",
    "{n}'s phone battery was at {k} percent.",
    "A colleague mentioned that last year's record had been {k}.",
]


def math_items(n):
    out = []
    for i in range(n):
        name = random.choice(NAMES)
        cont, unit, opener, adds, rems = SCENES[i % len(SCENES)]
        v = random.randint(40, 300)
        text = [opener.format(n=name, s=v)]
        day = 0
        for e in range(random.randint(8, 14)):
            r = random.random()
            when = random.choice(["Then", "Later", "After that", "Next", "Shortly after"])
            if e % 3 == 2:
                day += 1
                when = f"On {DAYS[day % 7]}"
            if r < 0.15:
                text.append(random.choice(DISTRACTORS).format(n=name, k=random.randint(3, 95)))
                continue
            if r < 0.25 and v % 2 == 0 and v >= 20:
                v //= 2
                text.append(f"{when}, exactly half of the {unit} in {cont} are taken out for an "
                            f"inspection and are never brought back.")
            elif r < 0.33 and v % 4 == 0 and v >= 20:
                v = v * 5 // 4
                text.append(f"{when}, the amount in {cont} grows by 25 percent of what was there.")
            elif r < 0.65 or v < 15:
                k = random.randint(5, 60)
                v += k
                text.append(f"{when}, {cont} " + random.choice(adds).format(k=k) + ".")
            else:
                k = random.randint(3, min(60, v - 5))
                v -= k
                text.append(f"{when}, {cont} " + random.choice(rems).format(k=k) + ".")
        text.append(f"How many {unit} are in {cont} at the end?")
        out.append({"category": "math_multistep", "task": cont.split()[-1],
                    "prompt": "Q: " + " ".join(text) + "\nA: Let's think step by step.",
                    "answer": str(v)})
    return out


# ===================================================================== long_context
CITIES = ["Lisbon", "Oslo", "Nairobi", "Lima", "Hanoi", "Cairo", "Dublin", "Warsaw",
          "Santiago", "Bangkok", "Athens", "Madrid", "Havana", "Kyoto", "Quito", "Riga"]
DEPTS = ["Logistics", "Finance", "Research", "Support", "Marketing", "Security"]
ITEMS = ["valves", "sensors", "cables", "batteries", "filters", "pumps", "gaskets", "relays"]


def long_items(n):
    out = []
    for i in range(n):
        n_rec = random.randint(28, 52)
        codes = random.sample(range(1000, 9999), n_rec)
        recs = [{"code": f"SH-{c}", "city": random.choice(CITIES), "dept": random.choice(DEPTS),
                 "item": random.choice(ITEMS), "qty": random.randint(1, 60),
                 "day": random.randint(1, 28), "clerk": random.choice(NAMES)} for c in codes]
        lines = [f"Shipment {r['code']} was dispatched on day {r['day']} of the month from the "
                 f"{r['city']} warehouse. It contained {r['qty']} {r['item']} for the {r['dept']} "
                 f"department and was signed off by {r['clerk']}." for r in recs]
        doc = ("The following is the monthly shipping log of a parts distributor. Read it carefully "
               "and answer the question at the end.\n\n" + "\n".join(lines))
        kind = i % 4
        if kind == 0:
            r = random.choice(recs)
            q, a = f"How many {r['item']} were in shipment {r['code']}?", r["qty"]
        elif kind == 1:
            r = random.choice(recs)
            q, a = f"Who signed off shipment {r['code']}?", r["clerk"]
        elif kind == 2:
            city = random.choice(recs)["city"]
            a = sum(r["city"] == city for r in recs)
            q = f"How many shipments in the log were dispatched from the {city} warehouse?"
        else:
            item = random.choice(recs)["item"]
            a = sum(r["qty"] for r in recs if r["item"] == item)
            q = f"What is the total number of {item} shipped across all shipments in the log?"
        out.append({"category": "long_context",
                    "task": ["lookup_qty", "lookup_clerk", "count", "sum"][kind],
                    "prompt": f"{doc}\n\nQ: {q}\nA:", "answer": str(a)})
    return out


# ===================================================================== code_trace
WORDS_CODE = ["benchmark", "raspberry", "quantization", "inference", "throughput",
              "embedding", "transformer", "attention", "tokenizer", "perplexity"]


def code_part(kind, v):
    """One block of Python that leaves its result in variable `v`."""
    if kind == 0:
        a, b, k = random.randint(2, 9), random.randint(12, 30), random.randint(2, 5)
        return (f"{v} = 0\nfor i in range({a}, {b}):\n    if i % {k} == 0:\n"
                f"        {v} += i * 2\n    elif i % {k + 1} == 1:\n        {v} -= 1\n")
    if kind == 1:
        xs = random.sample(range(1, 50), 9)
        return (f"xs = {xs}\nodd = sorted(x for x in xs if x % 2 == 1)\n"
                f"sq = [y * y for y in odd[:3]]\n{v} = sum(sq) + len(xs)\n")
    if kind == 2:
        m = random.randint(6, 12)
        return (f"def fib(n):\n    if n <= 1:\n        return n\n    return fib(n - 1) + fib(n - 2)\n"
                f"\n{v} = fib({m}) + fib({m - 3})\n")
    if kind == 3:
        w = random.choice(WORDS_CODE)
        return (f"counts = {{}}\nfor ch in \"{w}\":\n    counts[ch] = counts.get(ch, 0) + 1\n"
                f"{v} = max(counts.values()) * len(counts)\n")
    if kind == 4:
        n0 = random.randint(6, 40)
        return (f"n = {n0}\n{v} = 0\nwhile n != 1:\n    if n % 2 == 0:\n        n = n // 2\n"
                f"    else:\n        n = 3 * n + 1\n    {v} += 1\n")
    if kind == 5:
        r, c = random.randint(3, 5), random.randint(3, 5)
        return (f"grid = [[r * {c} + c for c in range({c})] for r in range({r})]\n"
                f"diag = sum(grid[i][i] for i in range(min({r}, {c})))\n"
                f"{v} = diag * 2 + grid[-1][-1]\n")
    if kind == 6:
        xs = [random.randint(1, 9) for _ in range(7)]
        return (f"stack = []\nfor x in {xs}:\n    if stack and stack[-1] < x:\n        stack.pop()\n"
                f"    else:\n        stack.append(x)\n{v} = sum(stack) * len(stack)\n")
    s = random.randint(3, 8)
    return (f"def g(a, b={s}):\n    return a * b - a // 2\n\n"
            f"{v} = g({random.randint(2, 9)}) + g({random.randint(2, 9)}, b={random.randint(2, 5)})\n")


def code_programs(n):
    out = []
    for i in range(n):
        kinds = random.sample(range(8), 3)
        src = "\n".join(code_part(k, f"r{j + 1}") for j, k in enumerate(kinds))
        op = random.choice(["r1 + r2 + r3", "r1 * 2 + r2 - r3", "(r1 + r2) % 97 + r3",
                            "max(r1, r2, r3) - min(r1, r2, r3)"])
        src += f"\nresult = {op}\nprint(abs(result))"
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            exec(src, {})
        out.append({"category": "code_trace", "task": "chain" + "".join(map(str, kinds)),
                    "prompt": ("Q: What number does the following Python program print? Trace "
                               f"every part carefully.\n\n```python\n{src}\n```\n"
                               "A: Let's trace the program step by step."),
                    "answer": buf.getvalue().strip()})
    return out


# ===================================================================== logic
ORD = {2: "second", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth", 7: "seventh",
       8: "eighth", 9: "ninth"}
PETS = ["cat", "dog", "parrot", "rabbit"]
COLS = ["red", "green", "blue", "yellow"]
DRINKS = ["tea", "coffee", "milk", "juice"]


def deduction_solutions(ppl, clues):
    """All assignments (pet, colour, drink per person) consistent with the clues."""
    sols = []
    for pets in itertools.permutations(PETS):
        for cols in itertools.permutations(COLS):
            for drs in itertools.permutations(DRINKS):
                w = {p: (pets[j], cols[j], drs[j]) for j, p in enumerate(ppl)}
                if all(c[0](w) for c in clues):
                    sols.append(w)
    return sols


def make_clue(ppl, truth):
    p, q = random.sample(ppl, 2)
    t = random.randrange(6)
    if t == 0:
        x = truth[p][1]
        return (lambda w, p=p, x=x: w[p][1] == x, f"{p} lives in the {x} house.")
    if t == 1:
        x = random.choice([c for c in COLS if c != truth[p][1]])
        return (lambda w, p=p, x=x: w[p][1] != x, f"{p} does not live in the {x} house.")
    if t == 2:
        x = random.choice([c for c in PETS if c != truth[p][0]])
        return (lambda w, p=p, x=x: w[p][0] != x, f"{p} does not own the {x}.")
    if t == 3:
        col, pet = truth[p][1], truth[p][0]
        return (lambda w, c=col, x=pet: any(v[1] == c and v[0] == x for v in w.values()),
                f"The person in the {col} house owns the {pet}.")
    if t == 4:
        pet, dr = truth[p][0], truth[p][2]
        return (lambda w, a=pet, b=dr: any(v[0] == a and v[2] == b for v in w.values()),
                f"The owner of the {pet} drinks {dr}.")
    x = random.choice([d for d in DRINKS if d != truth[q][2]])
    return (lambda w, q=q, x=x: w[q][2] != x, f"{q} never drinks {x}.")


def logic_items(n):
    out = []
    for i in range(n):
        kind = i % 3
        if kind == 0:   # ordering with redundant transitive clues
            k = random.randint(7, 10)
            people = random.sample(NAMES, k)                  # tallest first
            clues = [f"{people[j]} is taller than {people[j + 1]}." for j in range(k - 1)]
            for _ in range(random.randint(2, 4)):
                a, b = sorted(random.sample(range(k), 2))
                clues.append(f"{people[b]} is shorter than {people[a]}.")
            random.shuffle(clues)
            pos = random.randint(2, k - 1)
            q = (f"There are {k} friends: {', '.join(sorted(people))}. Nobody has the same "
                 f"height. " + " ".join(clues) + f" Who is the {ORD[pos]} tallest?")
            a, task = people[pos - 1], "ordering"
        elif kind == 1:  # multi-step calendar
            d0 = random.randrange(7)
            a1, w2, c3 = random.randint(15, 120), random.randint(2, 9), random.randint(1, 12)
            total = a1 + 7 * w2 - c3
            q = (f"Today is {DAYS[d0]}. A product launch is scheduled {a1} days from today. "
                 f"The team then postpones it by {w2} weeks. Later, the manager decides to move "
                 f"it {c3} days earlier than the postponed date. "
                 f"On what day of the week is the launch now?")
            a, task = DAYS[(d0 + total) % 7], "calendar"
        else:            # 4-person deduction with a unique solution
            ppl = random.sample(NAMES, 4)
            truth = dict(zip(ppl, zip(random.sample(PETS, 4), random.sample(COLS, 4),
                                      random.sample(DRINKS, 4))))
            target = random.choice(ppl)
            clues = []
            while len(deduction_solutions(ppl, clues)) != 1:
                clues.append(make_clue(ppl, truth))
            for c in list(clues):   # drop clues that are not needed, keeps puzzles tight
                rest = [x for x in clues if x is not c]
                if len(deduction_solutions(ppl, rest)) == 1:
                    clues = rest
            ask = random.choice(["pet", "drink"])
            a = truth[target][0] if ask == "pet" else truth[target][2]
            random.shuffle(clues)
            qtxt = (f"Which pet does {target} own?" if ask == "pet"
                    else f"What does {target} drink?")
            q = (f"Four neighbours, {', '.join(sorted(ppl))}, each live in a different house "
                 f"(red, green, blue or yellow), each own a different pet (cat, dog, parrot or "
                 f"rabbit) and each prefer a different drink (tea, coffee, milk or juice). "
                 + " ".join(c[1] for c in clues) + " " + qtxt)
            task = "deduction"
        out.append({"category": "logic", "task": task,
                    "prompt": f"Q: {q}\nA: Let's think step by step.", "answer": a})
    return out


# ===================================================================== fewshot_hard
WORDS = ["planet", "garden", "silver", "window", "basket", "rocket", "jungle", "marble",
         "candle", "pirate", "tunnel", "violin", "harbor", "falcon", "meadow", "lantern",
         "compass", "thunder", "blanket", "orchard", "library", "kitchen", "monster",
         "pencil", "dolphin", "island", "volcano", "trumpet", "biscuit", "cabinet"]
FS_LABELS = {"binary": ("Decimal", "Binary"), "reverse": ("Word", "Reversed"),
             "sort": ("Numbers", "Sorted"), "add4": ("Sum", "Result"),
             "vowels": ("Word", "Vowel count"), "caesar": ("Plain", "Shifted by three")}


def fs_example(task):
    if task == "binary":
        x = random.randint(9, 500)
        return str(x), format(x, "b")
    if task == "reverse":
        w = random.choice(WORDS)
        return w, w[::-1]
    if task == "sort":
        xs = random.sample(range(1, 99), 6)
        return ", ".join(map(str, xs)), ", ".join(map(str, sorted(xs)))
    if task == "add4":
        a, b = random.randint(1000, 9999), random.randint(1000, 9999)
        return f"{a} + {b}", str(a + b)
    w = random.choice(WORDS)
    if task == "vowels":
        return w, str(sum(ch in "aeiou" for ch in w))
    return w, "".join(chr((ord(c) - 97 + 3) % 26 + 97) for c in w)


def fewshot_items(n, shots=16):
    out = []
    tasks = list(FS_LABELS)
    for i in range(n):
        task = tasks[i % len(tasks)]
        exs, seen = [], set()
        while len(exs) < shots + 1:
            x, y = fs_example(task)
            if x not in seen:
                seen.add(x)
                exs.append((x, y))
        demos, (x, y) = exs[:shots], exs[shots]
        l1, l2 = FS_LABELS[task]
        body = "".join(f"{l1}: {a}\n{l2}: {b}\n\n" for a, b in demos)
        out.append({"category": "fewshot_hard", "task": task,
                    "prompt": body + f"{l1}: {x}\n{l2}:", "answer": y})
    return out


# ===================================================================== main
def main():
    rows = (math_items(N_EACH) + long_items(N_EACH) + code_programs(N_EACH)
            + logic_items(N_EACH) + fewshot_items(N_EACH))
    assert len(rows) == 300, len(rows)
    for i, r in enumerate(rows):
        assert re.match(r"\w", r["answer"]) and re.search(r"\w$", r["answer"]), r
        r["id"] = i
    out = Path(__file__).with_name("prompts_300_hard.jsonl")
    out.write_text("".join(json.dumps(r) + "\n" for r in rows))
    print(f"wrote {len(rows)} prompts to {out}")


if __name__ == "__main__":
    main()
