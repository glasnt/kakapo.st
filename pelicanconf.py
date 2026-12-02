AUTHOR = "Squark"
SITENAME = "Parrot avifauna"
SITESUBTITLE = "Ornithological stochasticity"
SITEURL = ""  # "https://kakapo.st"

PATH = "content"
THEME = "themes/cid"

TIMEZONE = "Pacific/Auckland"

ARTICLE_ORDER_BY = "title"
PAGE_ORDER_BY = "title"

DEFAULT_LANG = "EN"

BIRD_SUGGESTION_URL = (
    "https://github.com/glasnt/kakapo.st/issues/new?template=suggestion.md"
)

DEFAULT_PAGINATION = False

# Uncomment following line if you want document-relative URLs when developing
# RELATIVE_URLS = True


def sort_by_count(items, reverse=True):
    # Sort by number of items, reverse
    return sorted(items, key=lambda x: len(x[1]), reverse=reverse)


def sort_categories_last(categories, last_cat="unknown"):
    # Sorts alphabetically, but forces `last_cat` to the end using a tuple key
    return sorted(
        categories,
        key=lambda item: (
            item[0].name.lower() == last_cat.lower(),
            item[0].name.lower(),
        ),
    )


JINJA_FILTERS = {
    "sort_categories_last": sort_categories_last,
    "sort_by_count": sort_by_count,
}

CATEGORY_META = {
    "Aratinga solstitialis": {
        "wiki_slug": "Sun_conure",
        "ebird": "sunpar1",
        "description": "It lives in the northeastern part of South America."
    },
    "Ara ararauna": {
        "wiki_slug": "Blue-and-yellow_macaw", 
        "ebird": "baymac", 
        "description": "It is found across tropical Central and South America."
    },
    "Ara macao": {
        "wiki_slug": "Scarlet_macaw",
        "ebird": "scamac1",
        "description": "It is native to humid evergreen forests of tropical South America.",
    },
    "Eclectus roratus": {
        "wiki_slug": "Moluccan_eclectus",
        "ebird": "eclpar1",
        "description": "Specifically, a Male Moluccan eclectus. It lives in the Solomon Islands, Sumba, New Guinea and nearby islands, northeastern Australia, and the Maluku Islands.",
    },
    "Amazona viridigenalis": {
        "ebird": "recpar",
        "wiki_slug": "Red-crowned_amazon",
        "description": "It is an endangered amazon parrot native to northeastern Mexico and possibly southern Texas in the United States."
    },
    "Conuropsis carolinensis": {
        "ebird": "carpar",
        "wiki_slug": "Carolina_parakeet",
        "description": "This is an extinct bird. It was found in the eastern United States, from the Ohio Valley to the Gulf of Mexico."
    },
    "Eolophus roseicapilla": {
        "ebird": "Galah",
        "wiki_slug": "Galah",
        "description": "While this isn't an exact match, galahs are awesome."
    },
    "Platycercus elegans": {
        "ebird": "criros2",
        "wiki_slug": "Crimson_rosella",
        "description": "While this isn't an exact match, rosellas are awesome."
    },
    "unknown": {
        "description": "Unknown / Yet to be identified",
        "wiki_slug": "Jizz_(birding)",
    },
}
