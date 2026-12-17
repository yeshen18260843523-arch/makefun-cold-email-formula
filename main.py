"""Copy-and-fill cold email formula with subjects, opener, CTA, follow-up."""

from pathlib import Path

TEMPLATE_BLOCKS = (
    'Subject options: "Quick idea for {company}\'s {pain_point}" / '
    '"{first_name}, worth a look?" / '
    '"How {similar_company} cut {metric} by {result}"',
    "Hi {first_name} — noticed {specific_trigger} at {company}. "
    "Most {role} teams tell us {pain_point} eats {hours} hours a week.",
    "We help teams like {similar_company} fix that by {one_line_mechanism}, "
    "without {common_objection}.",
    "Open to a 15-minute look at how it'd work for {company}? "
    "If not, I'll close the loop.",
    "— {sender}",
    "Follow-up (day 3): {first_name}, floating this back up — happy to send "
    "a 2-minute teardown of {specific_trigger} instead of a call. Worth it?",
)
FORMULA_BUDGET = 1000


def assemble_formula() -> str:
    return "\n".join(TEMPLATE_BLOCKS)


def check_formula(formula: str) -> None:
    if len(formula) > FORMULA_BUDGET:
        raise ValueError(f"formula runs {len(formula)} chars; budget is {FORMULA_BUDGET}")
    subject_line = formula.splitlines()[0]
    if subject_line.count('"') < 6:
        raise ValueError("need three quoted subject variants")
    for slot in ("{first_name}", "{company}", "{pain_point}", "{sender}"):
        if slot not in formula:
            raise ValueError(f"missing fill-in slot {slot}")
    if "15-minute" not in formula:
        raise ValueError("the call to action must name its time cost")
    if "Follow-up (day 3)" not in formula:
        raise ValueError("the day-3 follow-up is required")
    if formula.count("{") != formula.count("}"):
        raise ValueError("fill-in placeholders must have balanced braces")
    if "{specific_trigger}" not in formula.splitlines()[-1]:
        raise ValueError("follow-up must reuse the original trigger")


def publish_formula() -> Path:
    formula = assemble_formula()
    check_formula(formula)
    outbox = Path("/output")
    try:
        outbox.mkdir(parents=True, exist_ok=True)
        destination = outbox / "entry.txt"
        destination.write_text(formula + "\n", encoding="utf-8")
    except OSError:
        destination = Path(__file__).resolve().parent / "entry.txt"
        destination.write_text(formula + "\n", encoding="utf-8")
    print(formula)
    print(f"characters: {len(formula)}")
    return destination


if __name__ == "__main__":
    publish_formula()
