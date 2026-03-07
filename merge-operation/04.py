import pandas as pd

df1 = pd.DataFrame({
    "CustomerID" : [1, 2, 3],
    "ProductID" : [101, 102, 103],
    "Product" : ["Laptop", "Phone", "Tablet"]
})

df2 = pd.DataFrame({
    "CustomerID" : [1, 2, 3],
    "ProductID" : [101, 102, 103],
    "Price" : [1000, 500, 300]
})

result = pd.merge(df1, df2, on = ["CustomerID", "ProductID"])

print(result)