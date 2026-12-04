"""Bitcoin Price Call: One Number, One Case (variant 3).

Writes a single 280-character forecast to /output/entry.txt:
one definite BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026,
plus the reasoning that produces that number and the range that would
invalidate the call.

The call is built from the market facts as of 4 Dec 2026, ~19:44 UTC:
BTC $49,157, down 4.9% in 24h and about 30% in 30 days, after the
3 Dec flush to $50,923 on $2.64B of liquidations. The $51,000 defence
failed and the $49,500 support was lost, so variant 1's rebound to
$53,400 is dead and variant 2's breakdown to $46,800 assumes fresh
selling that has not arrived. This variant takes the third side of
the trade: neither a rebound nor a breakdown, but a sideways pin.

The mechanism: after a 30% month and a $2.64B liquidation flush, both
sides are exhausted. Sellers have spent their ammunition and buyers
will not chase a falling knife, so with no fresh catalyst before
Saturday 21:00 WIB the price chops in a tight band and gravitates to
the old $49,500 level, which now acts as a magnet rather than support.
Pure stdlib, deterministic, no network.
"""

import os

# Grounded market facts (4 Dec 2026, ~19:44 UTC).
PRICE_NOW = 49_157
CHANGE_24H_PCT = -4.9
CHANGE_30D_PCT = -30
LOW_3_DEC = 50_923
LIQUIDATIONS_3_DEC_B = 2.64

# The call: a sideways pin at the old $49,500 level. From $49,157 the
# drift to $49,500 is a +0.7% move, the size of a quiet chop, not a
# trend. The band that defines the pin is $48,500-$50,000.
TARGET_PRICE = 49_500
RANGE_LOW = 48_500
RANGE_HIGH = 50_000

ENTRY_TEXT = (
    "BTC/USD $49,500 at 21:00 WIB, 5 Dec 2026. "
    "BTC is $49,157, down 4.9% in 24h and 30% in 30 days after "
    "the 3 Dec flush to $50,923 on $2.64B of liquidations. "
    "Sellers are spent and buyers will not chase, so price chops "
    "sideways and pins at $49,500. "
    "Invalid outside $48,500-$50,000."
)


def build_entry() -> str:
    """Return the forecast text, checking it against the kit gate first."""
    text = ENTRY_TEXT.strip()
    assert text, "entry must not be empty"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    assert f"${TARGET_PRICE:,}" in text, "entry must name the target price"
    assert "21:00 WIB" in text, "entry must name the target hour"
    assert "5 Dec 2026" in text, "entry must name the target date"
    assert f"${RANGE_LOW:,}" in text and f"${RANGE_HIGH:,}" in text, (
        "entry must name the invalidation range"
    )
    return text


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = build_entry()
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
