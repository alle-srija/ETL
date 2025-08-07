import pandas as pd
def transform(df):
    df = df.dropna() #total null values will drop
    df['order_data'] = pd.to_datetime(df['order_date'],errors='coerce') #Selecting two rows and If we have errors that should be retified 
    df['revenue'] = df['amount'] * 1.18   
    df = df.dropna()
    return df