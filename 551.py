print("=== Сортування словника за значеннями, спадання  ===")

countries_capitals = {
    'Ukraine': 'Kyiv',
    'Canada': 'Ottawa',
    'France': 'Paris',
    'Denmark': 'Copenhagen',
    'China': 'Beijing'
}

sorted_items = sorted(countries_capitals.items(), key=lambda item: item[1], reverse=True)

print("Відсортований список кортежів (країна, столиця):")
print(sorted_items)
