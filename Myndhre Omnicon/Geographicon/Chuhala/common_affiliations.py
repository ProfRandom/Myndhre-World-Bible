def find_common_affiliations(jasu_data, names_to_check):
    relationships = {}

    for name in names_to_check:
        affiliations = set()
        for synekal, details in jasu_data.items():
            if name in details["Affiliates"]:
                affiliations.add(synekal)
        relationships[name] = affiliations

    # Find common affiliations
    common_affiliations = (
        set.intersection(*relationships.values()) if relationships.values() else set()
    )

    return {
        "Compared Names": list(names_to_check),
        "Common Affiliations": list(common_affiliations),
        "Individual Affiliations": relationships,
    }


jasu_data = {
    "Innovation and Progress": {
        "Affiliates": [
            "Faishri Talis",
            "Damar Valen",
            "Thera Meyda",
            "Laira Nerul",
            "Elesara Valen",
        ]
    },
    "Social Welfare, Justice, and Mediation": {
        "Affiliates": [
            "Faishri Talis",
            "Thera Meyda",
            "Darek Erys",
            "Torwen Rulan",
            "Laira Nerul",
            "Marwa Derien",
            "Haal Derien",
            "Vera Rulan",
            "Korys Meyda",
            "Zara Lian",
        ]
    },
    "Natural Harmony": {"Affiliates": ["Vera Rulan", "Korys Meyda", "Jeida Sera"]},
    "Cultural Heritage and Preservation": {
        "Affiliates": ["Brán Nerul", "Azaab Sera", "Glustav Talis", "Lita Kaal"]
    },
    "Exploration and Expansion": {
        "Affiliates": [
            "Jeida Sera",
            "Darek Erys",
            "Laira Nerul",
            "Elesara Valen",
            "Damar Valen",
        ]
    },
    "Service, Balance, and Mediation": {
        "Affiliates": [
            "Jeida Sera",
            "Faishri Talis",
            "Thera Meyda",
            "Damar Valen",
            "Marwa Derien",
            "Zara Lian",
            "Haal Derien",
            "Korys Meyda",
            "Torwen Rulan",
            "Vera Rulan",
        ]
    },
    "Practices and Strategies": {
        "Affiliates": ["Faishri Talis", "Thera Meyda", "Joraan Kaal"]
    },
}

names_to_check = ["Laira Nerul", "Vera Rulan"]
result = find_common_affiliations(jasu_data, names_to_check)

print("Compared Names:")
for name in result["Compared Names"]:
    print(f" - {name}")

print("\nCommon Affiliations:")
for affiliation in result["Common Affiliations"]:
    print(f" - {affiliation}")

print("\nIndividual Affiliations:")
for name, affiliations in result["Individual Affiliations"].items():
    print(f" - {name}: {', '.join(affiliations)}")
