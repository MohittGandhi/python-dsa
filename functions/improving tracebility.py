def add_vat(price, vat_rate):
    return price * (100 +vat_rate)/100

orders = [100,300,333]

for items in orders:
    final_amount  = add_vat(items,10)
    print(f"Orignal: {items}, final price: {final_amount}")