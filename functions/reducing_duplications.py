def print_order(name, chai_type):
    print(f"{chai_type} Order for {name} ")

print_order("mohit","dhurendhar tea");

""" You're Creating a monthly report for a cafe's sales. Instead of pulling all logic in one place, break it down.
write a function generate_report() that calls:
fetch_sales()
filter_valid_orders()
summarize_data()
"""


def fetch_sales():
        print("fetching the sales data")
def filter_valid_order():
        print("filtering value based on data")
def summarize_data():
        print("Summarizing sales data")


def generate_report():
    fetch_sales()
    filter_valid_order()
    summarize_data()
    print("report is ready")

generate_report()