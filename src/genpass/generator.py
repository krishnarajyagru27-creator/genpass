from __future__ import annotations

import secrets
import string

AMBIGUOUS = set("O0Il1|`'\"")
DEFAULT_SYMBOLS = "!@#$%^&*()-_=+[]{}:,.?/"

WORD_LIST = [
    "amber", "anchor", "apple", "apron", "atlas", "bacon", "badge", "baker",
    "beacon", "berry", "bison", "blaze", "bloom", "brave", "brick", "brisk",
    "brook", "cabin", "candy", "cedar", "charm", "chess", "cider", "civic",
    "cliff", "cloud", "comet", "coral", "crane", "crisp", "crown", "daisy",
    "delta", "dune", "eagle", "ember", "fable", "falcon", "ferry", "flint",
    "flora", "forge", "frost", "gale", "globe", "grain", "grove", "harbor",
    "hazel", "honey", "ivory", "jolly", "juniper", "karma", "keystone", "knoll",
    "lemon", "linen", "lotus", "lunar", "maple", "marble", "meadow", "mirth",
    "moss", "noble", "north", "ocean", "olive", "onyx", "orbit", "otter",
    "panda", "pebble", "petal", "piano", "pixel", "plum", "prairie", "prism",
    "quartz", "quill", "raven", "ridge", "river", "robin", "sable", "sage",
    "solar", "spruce", "stone", "sunny", "tango", "thistle", "tiger", "topaz",
    "trail", "umber", "vale", "velvet", "vista", "walnut", "whale", "willow",
    "wren", "yonder", "zephyr",
]


def _filter_ambiguous(chars: str) -> str:
    return "".join(ch for ch in chars if ch not in AMBIGUOUS)


def build_charset(
    *,
    use_upper: bool = True,
    use_lower: bool = True,
    use_digits: bool = True,
    use_symbols: bool = True,
    avoid_ambiguous: bool = False,
    symbols: str = DEFAULT_SYMBOLS,
) -> str:
    parts: list[str] = []
    if use_lower:
        parts.append(string.ascii_lowercase)
    if use_upper:
        parts.append(string.ascii_uppercase)
    if use_digits:
        parts.append(string.digits)
    if use_symbols:
        parts.append(symbols)

    charset = "".join(parts)
    if avoid_ambiguous:
        charset = _filter_ambiguous(charset)

    # Ensure we still have characters to draw from.
    charset = "".join(dict.fromkeys(charset))  # preserve order, unique
    if not charset:
        raise ValueError("Character set is empty. Enable at least one character group.")
    return charset


def generate_password(
    length: int = 16,
    *,
    use_upper: bool = True,
    use_lower: bool = True,
    use_digits: bool = True,
    use_symbols: bool = True,
    avoid_ambiguous: bool = False,
    symbols: str = DEFAULT_SYMBOLS,
) -> str:
    if length < 4:
        raise ValueError("Password length must be at least 4.")

    pools: list[str] = []
    if use_lower:
        pools.append(string.ascii_lowercase)
    if use_upper:
        pools.append(string.ascii_uppercase)
    if use_digits:
        pools.append(string.digits)
    if use_symbols:
        pools.append(symbols)

    if avoid_ambiguous:
        pools = [_filter_ambiguous(p) for p in pools]

    pools = [p for p in pools if p]
    if not pools:
        raise ValueError("No character groups selected.")

    # Guarantee at least one char from each selected pool (when possible).
    password_chars: list[str] = []
    for pool in pools:
        password_chars.append(secrets.choice(pool))

    charset = "".join(pools)
    if len(charset) < 2:
        raise ValueError("Character set is too small to generate a secure password.")

    remaining = length - len(password_chars)
    password_chars.extend(secrets.choice(charset) for _ in range(remaining))

    # Shuffle securely.
    for i in range(len(password_chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        password_chars[i], password_chars[j] = password_chars[j], password_chars[i]

    return "".join(password_chars[:length])


def generate_passphrase(
    words: int = 4,
    *,
    separator: str = "-",
    capitalize: bool = False,
    include_number: bool = False,
) -> str:
    if words < 2:
        raise ValueError("Passphrase must contain at least 2 words.")
    if not WORD_LIST:
        raise ValueError("Word list is empty.")

    chosen = [secrets.choice(WORD_LIST) for _ in range(words)]
    if capitalize:
        chosen = [w.capitalize() for w in chosen]
    if include_number:
        idx = secrets.randbelow(len(chosen))
        chosen[idx] = f"{chosen[idx]}{secrets.randbelow(90) + 10}"
    return separator.join(chosen)
