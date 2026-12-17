urunler = ["LUNA", "BEAR", "UFO", "ISSA"]
urunler.append("IRIS")
print(urunler)
print(len(urunler))

# Döngü: listedeki her ürün için bir satır yazdır
for urun in urunler:
    print("Ürün:", urun)


def calculate_discount(price, rate):
    return price *(1-rate/100)
result = calculate_discount(200, 25)
print(result)

product = {"name": "LUNA", "price": 199, "in_stock": True}
print(product["name"])
product["price"] = 179
print(product)
for key, value in product.items():
    print(key, "->", value)