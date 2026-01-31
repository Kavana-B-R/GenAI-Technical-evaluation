import pandas as pd
import json
import re

orders = pd.read_csv('orders.csv')

with open('users.json', 'r') as f:
    users = pd.DataFrame(json.load(f))

with open('restaurants.sql', 'r') as f:
    sql_content = f.read()

pattern = r"INSERT INTO restaurants VALUES \((\d+),\s*'([^']*)',\s*'([^']*)',\s*([\d\.]+)\);"
matches = re.findall(pattern, sql_content)
restaurants = pd.DataFrame(matches, columns=['restaurant_id', 'restaurant_name', 'cuisine', 'rating'])

restaurants['restaurant_id'] = restaurants['restaurant_id'].astype(int)
restaurants['rating'] = restaurants['rating'].astype(float)

df_merged = orders.merge(users, on='user_id', how='left')

df_final = df_merged.merge(restaurants, on='restaurant_id', how='left', suffixes=('_order', '_master'))

df_final.to_csv('final_food_delivery_dataset.csv', index=False)
print("Final dataset saved successfully!")

print(" MCQ Answers ")

q1 = df_final[df_final['membership'] == 'Gold'].groupby('city')['total_amount'].sum().idxmax()
print(f"1. City with highest Gold revenue: {q1}")

q2 = df_final.groupby('cuisine')['total_amount'].mean().idxmax()
print(f"2. Cuisine with highest Avg Order Value: {q2}")

user_spend = df_final.groupby('user_id')['total_amount'].sum()
q3 = (user_spend > 1000).sum()
print(f"3. Distinct users spending > 1000: {q3}")

bins = [3.0, 3.5, 4.0, 4.5, 5.0]
labels = ['3.0 – 3.5', '3.6 – 4.0', '4.1 – 4.5', '4.6 – 5.0']
df_final['rating_range'] = pd.cut(df_final['rating'], bins=bins, labels=labels, include_lowest=True)
q4 = df_final.groupby('rating_range', observed=False)['total_amount'].sum().idxmax()
print(f"4. Rating range with highest revenue: {q4}")

gold_pct = (df_final['membership'] == 'Gold').mean() * 100
print(f"7. Percentage of Gold member orders: {round(gold_pct)}%")

print(" Numerical Answers ")

print(f"Total Gold orders: {(df_final['membership'] == 'Gold').sum()}")

hyd_rev = df_final[df_final['city'] == 'Hyderabad']['total_amount'].sum()
print(f"Hyderabad Total Revenue: {round(hyd_rev)}")

print(f"Distinct users ordered: {df_final['user_id'].nunique()}")

gold_avg = df_final[df_final['membership'] == 'Gold']['total_amount'].mean()
print(f"Gold Avg Order Value: {round(gold_avg, 2)}")

print(f"Orders with rating >= 4.5: {(df_final['rating'] >= 4.5).sum()}")