royxat = ["salom", 5, 10.5, "hello", 20]
natija = []
for element in royxat:
    if isinstance(element, str):
        natija.append(len(element))
    elif isinstance(element, (int, float)):
        natija.append(element ** 2)
print(natija)
