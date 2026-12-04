stock = {"popcorn": 6, "juice": 9, "nachos": 5, "candy": 8}


def read_amount(text):
    value = text.strip()
    if value.isdigit() is False:
        raise ValueError("amount must be a whole number")

    number = int(value)
    if not (1 <= number <= 10):
        raise ValueError("amount must be from 1 to 10")

    return number


def sell(stock, snack, amount):
    available = stock[snack]
    if amount > available:
        raise ValueError(f"only {available} left")

    stock[snack] -= amount


def handle_line(stock, line):
    parts = line.split(":")
    if len(parts) != 2:
        raise ValueError("use the format 'snack: amount'")

    snack = parts[0].strip().lower()
    amount = read_amount(parts[1])
    sell(stock, snack, amount)
    return (snack, amount)


inventory = dict(stock)
sold_items = {}
accepted = 0
rejected = 0

while True:
    entry = input("Enter a sale: ")
    if entry.strip().lower() == "done":
        break

    try:
        item, qty = handle_line(inventory, entry)
    except ValueError as err:
        rejected += 1
        print(f"{entry} -> {err}")
    except KeyError as err:
        rejected += 1
        print(f"{entry} -> unknown snack {err}")
    else:
        sold_items[item] = sold_items.get(item, 0) + qty
        accepted += 1
        print(f"{entry} -> sold")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if len(sold_items) == 0:
    print("Sold: none")
else:
    print("Sold:")
    for item, qty in sold_items.items():
        print(f"  {item}: {qty}")

    top_snack = next(iter(sold_items))
    top_qty = sold_items[top_snack]
    for item, qty in sold_items.items():
        if qty > top_qty:
            top_snack = item
            top_qty = qty

    print(f"Best seller: {top_snack} ({top_qty} portions)")

empty_snacks = [item for item, qty in inventory.items() if qty == 0]
if empty_snacks:
    print(f"Out of stock: {', '.join(empty_snacks)}")
else:
    print("Out of stock: none")