from collections import defaultdict

from validate_fish import (
    CHOICE_FIELDS,
    FISH_DIR,
    NUMBER_FIELDS,
    load_options,
    validate_files,
)


def count_stats(fish_list, errors):
    if errors:
        print("Waarschuwing, overgeslagen:")
        for err in errors:
            print(f" - {err}")

    stats = {field: defaultdict(int) for field in CHOICE_FIELDS + NUMBER_FIELDS}
    stats["colors"] = defaultdict(int)

    # Tel alle keuzes en kleuren van iedere vis.
    for fish in fish_list.values():
        for field in CHOICE_FIELDS + NUMBER_FIELDS:
            stats[field][fish[field]] += 1

        for color in fish["colors"].values():
            stats["colors"][color.lower()] += 1

    return stats
