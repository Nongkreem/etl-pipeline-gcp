import pandas as pd
import logging

logger = logging.getLogger(__name__)
 
def handle_missing_values(df):
    logger.info("Handle Missing Value...")
    missing_vulues = df.isna().sum()
    print("--> missing vulues")
    logger.info(f"Found {missing_vulues} missing value")
    df['quantity'] = df['quantity'].fillna(df['quantity'].median())
    df['order_date'] = df['order_date'].fillna('ไม่ระบุ')
    logger.info("Missing values handle successfully")
    return df

def remove_duplicate(df):
    logger.info("Remove duplicate record...")
    init_count = len(df)
    logger.info(f"Before remove: {init_count}")
    df_deduped = df.drop_duplicates(subset='order_id', keep='first')
    removed_count = init_count - len(df_deduped)
    logger.info(f"Removed {removed_count} duplicate records")
    return df_deduped

def standard_format(df):
    logger.info("Standard Format...")
    # df['order_date'] = pd.to_datetime(df['order_date'].astype(str), errors='coerce', dayfirst=True)
    invalid_date_before = df['order_date'].isna().sum()
    df['order_date'] = pd.to_datetime(df['order_date'],
                                      format='mixed',
                                      dayfirst=True,
                                      errors='coerce'
                                      )
    print(df['order_date'].head())
    invalid_date_after = df['order_date'].isna().sum()
    logger.info(f"Date standardization: {invalid_date_after - invalid_date_before} new invalid dates detected")
    return df

def cleaned_orders_csv(df):
    logger.info('Start cleaning data...')
    df = handle_missing_values(df)
    df = remove_duplicate(df)
    print(df._is_view) #เช็คว่าเป็น df ต้นฉบับ ไม่ใช่ slice(view)
    df = standard_format(df)
    logger.info('Cleaned data success...')
    return df