import numpy as np

transactions = np.array([
    [500, 10, 2],
    [1000, 14, 3],
    [5000, 23, 8],
    [800, 12, 1],
    [7000, 22, 10],
    [1500, 16, 4]
])

amounts = transactions[:, 0]
hours = transactions[:, 1]
frequencies = transactions[:, 2]

print("Transaction Dataset:")
print(transactions)

print("\nDataset Shape:")
print(transactions.shape)

print("\nNumber of Dimensions:")
print(transactions.ndim)

print("\nTotal Elements:")
print(transactions.size)

print("\nAverage Transaction Amount:")
print(np.mean(amounts))

print("\nMaximum Transaction Amount:")
print(np.max(amounts))

print("\nMinimum Transaction Amount:")
print(np.min(amounts))

print("\nTransaction Amount Variance:")
print(np.var(amounts))

print("\nTransaction Amount Standard Deviation:")
print(np.std(amounts))

high_value = transactions[transactions[:, 0] > 2000]

print("\nTransactions Above 2000:")
print(high_value)

late_transactions = transactions[transactions[:, 1] >= 22]

print("\nTransactions At or After 10 PM:")
print(late_transactions)
