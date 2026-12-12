from pathlib import Path
import sales_utils as su
#Step 3. In your main script, import the module, load sales.csv and use the functions.

DATA = Path(__file__).resolve().parent
sales = su.load_sales(DATA / "sales.csv")
print(sales)
print(su.total_by_product(sales))
print("Best seller:", su.best_seller(sales))