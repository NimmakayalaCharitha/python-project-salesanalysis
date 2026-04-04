from data_loader import DataLoader

loader = DataLoader("C:/Users/chari/OneDrive/Desktop/Arjun python/data/sales.csv")

data = loader.load_data()

if data is not None:
    data = loader.clean_data()
    print(data.head())
else:
    print("Data could not be loaded")