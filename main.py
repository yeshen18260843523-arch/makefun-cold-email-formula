"""A pocket cold-email formula any sales team can copy, fill, and send.

The pitch is deliberately modular: swap the bracketed facts, keep the
rhythm.  Three subject lines for A/B testing, a trigger-based opener,
one proof sentence, a low-pressure call to action with a polite exit,
and a day-4 follow-up that offers a one-pager instead of nagging.
"""

from pathlib import Path

# Each block is one line of the finished message, kept separate so a
# sender can tweak a single beat without rewriting the whole email.
SUBJECT_TRIO = (
    'Subjects: "{first_name}, quick fix for {pain_point}?" / '
    '"How {similar_company} cut {metric} by {result}" / '
    '"{company} + {outcome} in {timeframe}"'
)
TRIGGER_OPENER = (
    "Hi {first_name} — saw {trigger} at {company}. When {role} teams "
    "hit that, {pain_point} usually eats {hours} hours a week."
)
PROOF_SENTENCE = (
    "{product} helps teams like {similar_company} {outcome} by "
    "{mechanism} — no {objection}, live in {setup_time}."
)
GENTLE_ASK = (
    'Worth a 12-minute look Thursday? If timing\'s off, reply "later" '
    "and I'll vanish politely."
)
SIGN_OFF = "— {sender}"
DAY_FOUR_NUDGE = (
    "Follow-up (day 4): {first_name}, one-pager instead? I mapped how "
    '{company} could {outcome} without {objection}. Reply "send" '
    "and it's yours."
)

FORMULA_LINES = (
    SUBJECT_TRIO,
    TRIGGER_OPENER,
    PROOF_SENTENCE,
    GENTLE_ASK,
    SIGN_OFF,
    DAY_FOUR_NUDGE,
)

# Every slot a sender must personalise before hitting send.
PERSONALISATION_SLOTS = (
    "{first_name}",
    "{pain_point}",
    "{similar_company}",
    "{metric}",
    "{result}",
    "{company}",
    "{outcome}",
    "{timeframe}",
    "{trigger}",
    "{role}",
    "{hours}",
    "{product}",
    "{mechanism}",
    "{objection}",
    "{setup_time}",
    "{sender}",
)

CHARACTER_BUDGET = 1000


def assemble_formula():
    """Stitch the blocks into the copy-paste-ready message."""
    return "\n".join(FORMULA_LINES)


def audit_formula(text):
    """Refuse to ship a formula that breaks the contest rules."""
    if len(text) > CHARACTER_BUDGET:
        raise ValueError(
            f"formula is {len(text)} characters, over the {CHARACTER_BUDGET} cap"
        )

    subject_line = text.splitlines()[0]
    quoted_variants = subject_line.count('"') // 2
    if quoted_variants < 3:
        raise ValueError("need at least three quoted subject variants")

    missing = [slot for slot in PERSONALISATION_SLOTS if slot not in text]
    if missing:
        raise ValueError(f"missing placeholders: {', '.join(missing)}")

    if "Worth a 12-minute look Thursday?" not in text:
        raise ValueError("call to action is missing")
    if "Follow-up (day 4):" not in text:
        raise ValueError("follow-up message is missing")

    # Extra guard: every placeholder brace must come in a matched pair,
    # and no line may be blank, so the pasted email never looks broken.
    if text.count("{") != text.count("}"):
        raise ValueError("unbalanced placeholder braces")
    if any(not line.strip() for line in text.splitlines()):
        raise ValueError("formula contains a blank line")


def deliver(text):
    """Write the entry, preferring /output and falling back locally."""
    payload = text + "\n"
    try:
        destination = Path("/output/entry.txt")
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(payload, encoding="utf-8")
        return destination
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(payload, encoding="utf-8")
        return fallback


def main():
    formula = assemble_formula()
    audit_formula(formula)
    written_to = deliver(formula)
    print(f"wrote {len(formula)} characters to {written_to}")


if __name__ == "__main__":
    main()
