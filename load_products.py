from pathlib import Path


def load_products():
    products = []
    for file_path in sorted(Path("knowledge").glob("*.md")):
        lines = file_path.read_text(encoding="utf-8").splitlines()
        product = {"Name": lines[0].replace("# ", "")}
        for line in lines[1:]:
            if line.startswith("- "):
                field, value = line[2:].split(": ", 1)
                product[field] = value
        product["Price PLN"] = float(product["Price PLN"])
        products.append(product)
    return products


if __name__ == "__main__":
    budget = float(input("Your budget in PLN: "))
    products = load_products()

    affordable_products = [product for product in products if product["Price PLN"] <= budget]

    if len(affordable_products) == 0:
        cheapest_price = min([product["Price PLN"] for product in products])
        print("Sorry, nothing fits this budget. Our cheapest product costs", cheapest_price, "PLN.")
    else:
        for product in affordable_products:
            print(product["Name"], "|", product["Price PLN"], "PLN |", product["Main purpose"])
            