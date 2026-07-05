import pandas as pd

#load data
df = pd.read_csv('D:\\Project\\med_app_pred\\source_data\\Medical_appointment_data.csv')
df.info()
df.head(10)
df.describe()

# Returns the count of null values from each column
print("Null Values:",df.isnull().sum())

#To check for Duplicate entries in the Dataframe-
duplicates = df[df.duplicated()]
print("Duplicates:",duplicates)

#standardizing column names
df.columns=df.columns.str.strip().str.lower().str.replace(" ","_")
print(df.columns)

#Filling null categorical values with 'unkown'
cat_cols = [
    'specialty',
    'disability',
    'place'
]

for col in cat_cols:
    df[col] = df[col].fillna('Unknown')

#Filling age value with median
df['age'] = df['age'].fillna(df['age'].median())

#Filling weather columns with median
weather_cols = [
    'average_temp_day',
    'average_rain_day',
    'max_temp_day',
    'max_rain_day'
]

for col in weather_cols:
    df[col] = df[col].fillna(df[col].median())

#Formatting the date column
df['appointment_date_continuous'] = pd.to_datetime(
    df['appointment_date_continuous']
)

#creating new derived features

df['day'] = df['appointment_date_continuous'].dt.day
df['month'] = df['appointment_date_continuous'].dt.month
df['year'] = df['appointment_date_continuous'].dt.year
#df['weekday'] = df['appointment_date_continuous'].dt.day_name()
df['is_weekend'] = (
    df['appointment_date_continuous'].dt.dayofweek >= 5
).astype(int)
df['is_month_start'] = df['appointment_date_continuous'].dt.is_month_start.astype(int)
df['is_month_end'] = df['appointment_date_continuous'].dt.is_month_end.astype(int)

df=df.drop('appointment_date_continuous',axis=1)
df.info()

#saving the csv file
df.to_csv('D:\\Project\\med_app_pred\\cleaned_data\\Medical_appointment_data.csv', index=False)

