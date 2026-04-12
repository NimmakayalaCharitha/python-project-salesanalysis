from data_loader import DataLoader
from total_sales import TotalSales

loader = DataLoader("C:/Users/chari/OneDrive/Desktop/Arjun python/data/sales.csv")

data = loader.load_data()

if data is not None:
    data = loader.clean_data()

    total_sales = TotalSales(data)
    result = total_sales.calculate_total_sales()

    print("Total Sales:", result)

else:
    print("Data could not be loaded")