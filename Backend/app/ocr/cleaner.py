import re


NOISE_PATTERNS = [
    r"^\s*$",
    r"^thank you.*",
    r"^visit again.*",
    r"^powered by.*",
]


def normalize_line(
    line: str
):

    line = line.strip()

    line = re.sub(
        r"\s+",
        " ",
        line
    )

    return line


def should_remove_line(
    line: str
):

    lower = line.lower()

    for pattern in NOISE_PATTERNS:

        if re.match(
            pattern,
            lower
        ):
            return True

    return False


def clean_ocr_lines(
    lines: list[str]
):

    cleaned = []

    previous = None

    for line in lines:

        line = normalize_line(
            line
        )

        if not line:
            continue

        if should_remove_line(
            line
        ):
            continue


        if line == previous:
            continue

        cleaned.append(line)

        previous = line

    return cleaned