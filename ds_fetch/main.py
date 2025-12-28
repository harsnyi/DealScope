import argparse

from scraper import Scraper
from utils import load_config


def main():
    parser = argparse.ArgumentParser(
        description="Run the scraper with a YAML config file."
    )
    parser.add_argument(
        "--config",
        type=str,
        required=True,
        help="Path to the YAML config file containing categories",
    )
    args = parser.parse_args()
    categories = load_config(args.config)
    scraper = Scraper(categories)
    scraper.run()
    scraper.save_summary()


if __name__ == "__main__":
    main()
