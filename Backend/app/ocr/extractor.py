import re
import dateparser


DATE_REGEXES = [
    r"\b\d{2}/\d{2}/\d{2,4}\b",
    r"\b\d{2}-\d{2}-\d{2,4}\b",
    r"\b\d{2}-\d{2}-\d{4}\b",
    r"\b[A-Za-z]{3}\s\d{1,2}\s\d{4}\b",
]


AMOUNT_REGEX = r"\d{1,3}(?:,\d{3})*(?:\.\d{2})?"


HIGH_TOTAL_KEYWORDS = [
    "grand total",
    "bill total",
    "amount payable",
    "net amount",
]


MEDIUM_TOTAL_KEYWORDS = [
    "total",
]


LOW_TOTAL_KEYWORDS = [
    "subtotal",
    "sub total",
]


EXCLUDED_ITEM_WORDS = [
    "gst",
    "cgst",
    "sgst",
    "tax",
    "vat",
    "discount",
    "total",
    "subtotal",
    "service charge",
]


ADDRESS_WORDS = [
    "road",
    "street",
    "lane",
    "nagar",
    "block",
    "india",
    "city",
    "floor",
]



def extract_date(
    lines: list[str]
):

    for line in lines:

        for pattern in DATE_REGEXES:

            match = re.search(
                pattern,
                line
            )

            if match:

                parsed = dateparser.parse(
                    match.group()
                )

                if parsed:

                    return (
                        parsed.date()
                        .isoformat()
                    )

    return None



def merchant_score(
    line: str,
    position: int
):

    score = 0

    lower = line.lower()

    if position <= 5:
        score += 5

    if not any(
        char.isdigit()
        for char in line
    ):
        score += 3

    if len(line) > 4:
        score += 2

    if len(line) < 40:
        score += 2

    if any(
        word in lower
        for word in ADDRESS_WORDS
    ):
        score -= 6

    return score


def extract_merchant(
    lines: list[str]
):

    candidates = []

    for idx, line in enumerate(lines[:10]):

        score = merchant_score(
            line,
            idx
        )

        candidates.append(
            (line, score)
        )

    candidates.sort(
        key=lambda x: x[1],
        reverse=True
    )

    return candidates[0][0]



def total_score(
    line: str,
    amount: float,
    idx: int,
    total_lines: int
):

    lower = line.lower()

    score = 0

    if idx >= total_lines * 0.6:
        score += 3

    if any(
        keyword in lower
        for keyword in HIGH_TOTAL_KEYWORDS
    ):
        score += 20

    elif any(
        keyword in lower
        for keyword in MEDIUM_TOTAL_KEYWORDS
    ):
        score += 10

    elif any(
        keyword in lower
        for keyword in LOW_TOTAL_KEYWORDS
    ):
        score += 4

    score += amount / 1000

    return score


def extract_total(
    lines: list[str]
):

    candidates = []

    for idx, line in enumerate(lines):

        amounts = re.findall(
            AMOUNT_REGEX,
            line
        )

        if not amounts:
            continue

        try:

            amount = float(
                amounts[-1]
                .replace(",", "")
            )

        except:
            continue

        score = total_score(
            line,
            amount,
            idx,
            len(lines)
        )

        candidates.append(
            (amount, score)
        )

    if not candidates:
        return None

    candidates.sort(
        key=lambda x: x[1],
        reverse=True
    )

    return candidates[0][0]



def contains_excluded_words(
    line: str
):

    lower = line.lower()

    return any(
        word in lower
        for word in EXCLUDED_ITEM_WORDS
    )


def clean_item_name(
    text: str
):

    text = re.sub(
        AMOUNT_REGEX,
        "",
        text
    )

    text = re.sub(
        r"\d+",
        "",
        text
    )

    return text.strip()


def parse_inline_items(
    lines
):

    items = []

    for line in lines:

        if contains_excluded_words(
            line
        ):
            continue

        amounts = re.findall(
            AMOUNT_REGEX,
            line
        )

        if not amounts:
            continue

        has_text = bool(
            re.search(
                r"[A-Za-z]",
                line
            )
        )

        if not has_text:
            continue

        price = float(
            amounts[-1]
            .replace(",", "")
        )

        name = clean_item_name(
            line
        )

        if len(name) < 3:
            continue

        items.append({
            "name": name,
            "qty": 1,
            "price": price
        })

    return items


def parse_multiline_items(
    lines
):

    items = []

    i = 0

    while i < len(lines):

        line = lines[i]

        if contains_excluded_words(
            line
        ):
            i += 1
            continue

        if i + 3 >= len(lines):
            break

        qty_line = lines[i + 1]

        price_line = lines[i + 2]

        amount_line = lines[i + 3]

        if (
            qty_line.isdigit()
            and re.fullmatch(
                AMOUNT_REGEX,
                price_line
            )
            and re.fullmatch(
                AMOUNT_REGEX,
                amount_line
            )
        ):

            items.append({
                "name": line,
                "qty": int(qty_line),
                "price": float(
                    price_line
                )
            })

            i += 4
            continue

        i += 1

    return items


def parse_compact_items(
    lines
):

    items = []

    for i in range(len(lines) - 2):

        name = lines[i]

        qty_line = lines[i + 1]

        total_line = lines[i + 2]

        compact_match = re.search(
            r"(\d+)\s*@\s*(\d+)",
            qty_line
        )

        amount_match = re.search(
            AMOUNT_REGEX,
            total_line
        )

        if (
            compact_match
            and amount_match
        ):

            qty = int(
                compact_match.group(1)
            )

            unit_price = float(
                compact_match.group(2)
            )

            items.append({
                "name": name,
                "qty": qty,
                "price": unit_price
            })

    return items


def extract_items(
    lines
):

    all_items = []

    parsers = [
        parse_inline_items,
        parse_multiline_items,
        parse_compact_items,
    ]

    for parser in parsers:

        try:

            parsed = parser(lines)

            all_items.extend(parsed)

        except:
            pass


    unique = {}

    for item in all_items:

        key = (
            item["name"],
            item["price"]
        )

        unique[key] = item

    return list(
        unique.values()
    )