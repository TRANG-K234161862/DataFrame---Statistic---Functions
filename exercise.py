import pandas as pd

def find_orders_within_range(df, minValue, maxValue):
    # tổng giá trị từng đơn hàng (fix warning với include_groups=False)
    order_totals = df.groupby('OrderID').apply(
        lambda x: (x['UnitPrice'] * x['Quantity'] * (1 - x['Discount'])).sum(),
        include_groups=False
    )
    # lọc đơn hàng trong khoảng min-max
    orders_within_range = order_totals[(order_totals >= minValue) & (order_totals <= maxValue)]
    # danh sách mã đơn hàng duy nhất
    unique_orders = df[df['OrderID'].isin(orders_within_range.index)]['OrderID'].drop_duplicates().tolist()

    return unique_orders

# Đọc file CSV
df = pd.read_csv("../datasets/SalesTransactions.csv")
df.columns = df.columns.str.strip().str.replace(" ", "")

print("Tên các cột sau khi chuẩn hóa:", df.columns.tolist())
print(df.head())

# Nhập min, max
minValue = float(input("Nhập giá trị min: "))
maxValue = float(input("Nhập giá trị max: "))

# Tìm đơn hàng
result = find_orders_within_range(df, minValue, maxValue)
print(f"Danh sách các hóa đơn trong phạm vi giá trị từ {minValue} đến {maxValue} là: {result}")
