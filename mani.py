import pandas as pd


data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age': [20, 21, 19, 22, 20],
    'Grade': ['A', 'B', 'A', 'C', 'B'],
    'Marks': [85, 78, 92, 65, 88],
    'City': ['New York', 'Los Angeles', 'New York', 'Chicago', 'Los Angeles']
}


df = pd.DataFrame(data)

print("Initial DataFrame:")
print(df)


high_scorers = df[df['Marks'] > 80]
print("\nStudents with Marks > 80:")
print(high_scorers)


df['Pass/Fail'] = df['Marks'].apply(lambda x: 'Pass' if x >= 50 else 'Fail')
print("\nDataFrame with 'Pass/Fail' column:")
print(df)


sorted_df = df.sort_values(by='Marks', ascending=False)
print("\nDataFrame sorted by Marks (descending):")
print(sorted_df)


grade_group = df.groupby('Grade')['Marks'].mean()
print("\nAverage Marks by Grade:")
print(grade_group)

city_counts = df['City'].value_counts()
print("\nNumber of students from each city:")
print(city_counts)

df_dropped = df.drop(columns=['City'])
print("\nDataFrame after dropping 'City' column:")
print(df_dropped)
