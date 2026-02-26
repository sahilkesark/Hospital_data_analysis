import logging

from src.gold import run_gold_layer
from src.utils import setup_logger
from src.bronze import run_bronze_layer
from src.silver import run_silver_layer
from src.visualize import run_visualizations
def main():
    setup_logger()
    logging.info("Pipeline Execution Started")
    run_bronze_layer()
    run_silver_layer()
    run_gold_layer()
    run_visualizations()

    logging.info("Pipeline Execution Finished")

if __name__ == "__main__":
    main()