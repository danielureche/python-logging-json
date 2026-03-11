import logging
from process import read_json, generate_csv

logging.basicConfig(
    level=logging.DEBUG,   # shows DEBUG onwards
    format="%(asctime)s [%(levelname)s] (%(name)s) %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    filename="app.log",   # save logs to file
    filemode="a"          # append (accumulates logs, does not overwrite)
)

logger = logging.getLogger(__name__)

def main():
    json_path = "users.json"
    csv_path = "users_report.csv"

    try:
        users = read_json(json_path)
        generate_csv(users, csv_path)
        logger.info("Process completed successfully")
    except Exception:
        logger.critical("The process failed")


if __name__ == "__main__":
    main()
