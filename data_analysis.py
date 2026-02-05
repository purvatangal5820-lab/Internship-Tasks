import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset('tips')
df.to_csv('sample_tips.csv', index=False)  
df = pd.read_csv('sample_tips.csv')  

print("First 5 rows:")
print(df.head())
print(f"\nDataset shape: {df.shape}")

average_tip = df['tip'].mean()
average_bill = df['total_bill'].mean()
print(f"\nAverage tip: ${average_tip:.2f}")
print(f"Average total bill: ${average_bill:.2f}")

print("\nSummary statistics:")
print(df.describe())

plt.figure(figsize=(8, 5)) 
avg_tip_by_day = df.groupby('day')['tip'].mean()
avg_tip_by_day.plot(kind='bar', color='skyblue')
plt.title('Average Tip by Day')
plt.xlabel('Day')
plt.ylabel('Average Tip')
plt.xticks(rotation=45)
plt.show()

plt.figure(figsize=(8, 5))  
plt.scatter(df['total_bill'], df['tip'], alpha=0.5, color='green')
plt.title('Scatter Plot: Total Bill vs. Tip')
plt.xlabel('Total Bill')
plt.ylabel('Tip')
plt.grid(True)
plt.show()

plt.figure(figsize=(8, 6))
numerical_df = df.select_dtypes(include=['float64', 'int64'])
sns.heatmap(numerical_df.corr(), annot=True, cmap='coolwarm', linewidths=0.5)
plt.title('Correlation Heatmap')
plt.show()

print("\nInsights:")
print("- Tips average ~$3, with bills ~$20, indicating ~15% tipping.")
print("- Highest tips on Sundays; positive correlation between bill size and tip.")
print("- Larger parties tend to spend and tip more.")