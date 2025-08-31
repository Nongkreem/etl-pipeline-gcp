import pandas as pd
import logging
logger = logging.getLogger(__name__)
def extract_orders_csv(filepath):
    logger.info('Extract Data...')
    try:
        df = pd.read_csv(filepath);
        print(df.head())
        return df
    except Exception as e:
        print (f"Data extraction failed: {str(e)}")
