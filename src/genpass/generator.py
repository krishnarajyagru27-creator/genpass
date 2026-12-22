from __future__ import annotations

import secrets
import string

AMBIGUOUS = set("O0Il1|`'\"")
DEFAULT_SYMBOLS = "!@#$%^&*()-_=+[]{}:,.?/"

WORD_LIST = [
    "acorn", "adobe", "agate", "almond", "arpan", "arrow", "aspen", "auburn",
    "badger", "bagel", "ballad", "banjo", "basalt", "basil", "basket", "batch",
    "bazaar", "beaver", "beech", "bell", "birch", "blackbird", "blanket", "blossom",
    "bluebird", "bobcat", "bolt", "bonnet", "book", "boot", "boulder", "bounty",
    "boxwood", "bramble", "brandy", "breze", "bridge", "bronze", "bubble", "bucket",
    "buffalo", "buggy", "bulb", "bullfinch", "bumble", "bundle", "burrow", "bushel",
    "butter", "button", "cabana", "cactus", "camera", "campfire", "candle", "canvas",
    "canyon", "cascade", "castle", "catkin", "cattle", "celery", "cellar", "chalk",
    "chariot", "chestnut", "chickadee", "chimney", "chocolate", "chunk", "cinder", "cinnamon",
    "circus", "citron", "clover", "clutch", "cobalt", "cobweb", "cocoa", "cockpit",
    "coconut", "codling", "collar", "compass", "copper", "corbie", "cotton", "coupe",
    "cove", "cradle", "crater", "cricket", "crocus", "crochet", "crumble", "crumb",
    "cupboard", "curlew", "custom", "cyclone", "daffodil", "damson", "dancer", "dapple",
    "daybreak", "deacon", "dewdrop", "diadem", "dipper", "disco", "dock", "doctor",
    "dogwood", "domino", "doorway", "dowel", "dragon", "drift", "drum", "duckling",
    "dusk", "echo", "edelweiss", "elder", "elm", "elixir", "emerald", "engine",
    "espresso", "evening", "evergreen", "exchange", "eyebrow", "fabric", "falconry", "feather",
    "fennel", "fern", "festival", "fiddle", "field", "figurine", "firefly", "fjord",
    "flamingo", "flask", "flax", "flock", "flour", "flute", "foil", "forest",
    "fountain", "foxglove", "freckle", "fret", "frigate", "frog", "frontier", "fudge",
    "gadget", "gazelle", "gecko", "gelato", "gemstone", "ginger", "giraffe", "glacier",
    "glimmer", "goblet", "goggles", "goldfinch", "gooseberry", "gorge", "grackle", "granite",
    "grape", "grasshopper", "gravity", "grebe", "grenade", "guitar", "gull", "gumdrop",
    "habitat", "hammock", "hamper", "handkerchief", "happiness", "harbor", "harvest", "hazelnut",
    "hearth", "hedgehog", "heliotrope", "heron", "hickory", "hilltop", "hobbit", "hollow",
    "holly", "homestead", "horizon", "hornet", "hound", "hummingbird", "hurdle", "husk",
    "icicle", "igloo", "indigo", "inkwell", "island", "ivy", "jackal", "jacket",
    "jaguar", "jasmine", "jellybean", "jigsaw", "journey", "jubilee", "jug", "jungle",
    "juniper", "kayak", "kettle", "kingfisher", "kitten", "knapsack", "knight", "knot",
    "koala", "ladder", "lagoon", "lamp", "lantern", "larch", "lark", "latch",
    "lavender", "lawyer", "leaflet", "leather", "lemming", "leopard", "liberty", "lilac",
    "limestone", "linnet", "lion", "lizard", "lobster", "locust", "loom", "loon",
    "lotus", "lumber", "lupine", "lynx", "macaw", "magnet", "magnolia", "mahogany",
    "mallard", "mallow", "manatee", "mandolin", "mango", "manor", "maple", "marigold",
    "marmot", "marsh", "marten", "mask", "mason", "mast", "matinee", "meadowlark",
    "melody", "melon", "mercury", "mermaid", "mesa", "meteor", "midnight", "millet",
    "millstone", "mimosa", "minnow", "mint", "mirror", "mistletoe", "monarch", "mongoose",
    "moonshine", "moorhen", "morning", "mortar", "mosaic", "moss", "mulberry", "mule",
    "mushroom", "muskrat", "naphthalene", "nectar", "needle", "nest", "nettle", "newspaper",
    "nightjar", "nomad", "noodle", "notebook", "nutmeg", "oasis", "obelisk", "ocean",
    "ocelot", "octopus", "olive", "onion", "onyx", "opal", "orange", "orchard",
    "orchid", "oriole", "osprey", "otter", "owl", "oxide", "oyster", "paddle",
    "palace", "palm", "panther", "paper", "paradise", "parakeet", "parchment", "parlor",
    "parsnip", "partridge", "pastel", "pastry", "patch", "peacock", "peanut", "pear",
    "peat", "pebble", "pecan", "pelican", "pepper", "persimmon", "petunia", "pheasant",
    "phoenix", "piano", "picnic", "pigeon", "pilgrim", "pinecone", "pistachio", "plaster",
    "platypus", "plum", "plume", "pocket", "polar", "polka", "pomegranate", "poncho",
    "pond", "poplar", "poppy", "porcelain", "porcupine", "postcard", "pottery", "prairie",
    "pretzel", "prism", "privet", "puffin", "pumpkin", "puppet", "quail", "quarry",
    "quartz", "quiche", "quill", "quilt", "radish", "rainbow", "raisin", "ramble",
    "raspberry", "rattlesnake", "raven", "ravine", "rebec", "redwood", "reef", "reindeer",
    "relic", "rhinoceros", "rhubarb", "ribbon", "ridge", "river", "robin", "rocket",
    "rodent", "rooftop", "rosemary", "rosewood", "rowboat", "rubber", "ruby", "rugby",
    "saddle", "saffron", "sage", "sailboat", "salmon", "sandal", "sapphire", "sardine",
    "satchel", "scarecrow", "scarlet", "schooner", "scooter", "screwdriver", "seagull", "seashell",
    "sequoia", "shadow", "shamrock", "shanghai", "shovel", "shrimp", "sienna", "silver",
    "skylark", "slate", "sleeve", "sloth", "smoke", "snapdragon", "snowdrop", "snowflake",
    "socks", "soda", "sofa", "songbird", "sorghum", "sparrow", "spatula", "speckle",
    "spider", "spinach", "spindle", "spire", "spruce", "squirrel", "starfish", "starling",
    "stave", "steam", "steel", "stethoscope", "stone", "stork", "storm", "strawberry",
    "studio", "sturgeon", "sugar", "summit", "sunbeam", "sunflower", "sunrise", "sunset",
    "swallow", "swan", "sweater", "sycamore", "syrup", "tabby", "tablet", "tadpole",
    "taffy", "tango", "tapestry", "tapioca", "tarantula", "teacup", "teapot", "teddy",
    "tequila", "terracotta", "thistle", "thunder", "thyme", "tiger", "timber", "toad",
    "toast", "toddler", "tomato", "topaz", "tornado", "tortoise", "totem", "tourmaline",
    "toucan", "tower", "trailer", "trail", "trolley", "trophy", "trout", "truffle",
    "trumpet", "tulip", "tuna", "tundra", "turbine", "turkey", "turquoise", "turtle",
    "twilight", "umbrella", "umber", "unicorn", "universe", "vale", "valley", "vanilla",
    "velvet", "verbena", "vermilion", "vessel", "violet", "violin", "viper", "vista",
    "volcano", "waffle", "walnut", "walrus", "wander", "warbler", "wardrobe", "wasabi",
    "waterfall", "watermelon", "weasel", "weather", "weaver", "webcam", "whippet", "whistle",
    "whale", "wicker", "widow", "willow", "window", "windmill", "wing", "winter",
    "wolf", "wombat", "woodpecker", "wool", "wren", "yacht", "yarrow", "yearling",
    "yodel", "yogurt", "yonder", "zebra", "zenith", "zephyr", "zinnia", "zipper",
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

    charset = build_charset(
        use_upper=use_upper, use_lower=use_lower, use_digits=use_digits,
        use_symbols=use_symbols, avoid_ambiguous=avoid_ambiguous, symbols=symbols,
    )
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
    words: int = 6,
    *,
    separator: str = "-",
    capitalize: bool = False,
    include_number: bool = False,
) -> str:
    if words < 2:
        raise ValueError("Passphrase must contain at least 2 words.")
    if words > len(WORD_LIST):
        raise ValueError(f"Cannot pick more than {len(WORD_LIST)} unique words.")
    if not separator:
        raise ValueError("Separator cannot be empty.")

    rng = secrets.SystemRandom()
    chosen = rng.sample(WORD_LIST, words)
    if capitalize:
        chosen = [w.capitalize() for w in chosen]
    if include_number:
        idx = secrets.randbelow(len(chosen))
        chosen[idx] = f"{chosen[idx]}{secrets.randbelow(90) + 10}"
    return separator.join(chosen)
