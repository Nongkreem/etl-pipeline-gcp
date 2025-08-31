from extract import extract_orders_csv
from transform import cleaned_orders_csv
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def main():
    logging.info("Starting ETL pipeline...")
    df = extract_orders_csv('./data/orders.csv')
    df = cleaned_orders_csv(df);
    
    logging.info("ETL pipeline completed.")

if __name__ == "__main__":
    main()