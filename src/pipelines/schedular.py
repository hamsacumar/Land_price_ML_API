import schedule
import time
from datetime import datetime, timedelta

from src.features.transform import transform
from src.scraper.ikman_scraper import IkmanScraper
from src.scraper.dedupe import filter_new_data
from src.scraper.save_data import save_to_db
from src.database.state import update_last_run, get_last_run
from src.pipelines.export_csv import export_csv
from src.ml.ml_pipeline import ml_run

# ML PIPELINE
from src.ml.preprocess import preprocess
from src.ml.improve import tune_model
from src.ml.train import train_model
from src.ml.save_model import save_artifacts


# =========================================
# MAIN PIPELINE JOB
# =========================================

def job():

    print("Running monthly pipeline...")

    # =========================================
    # SCRAPE DATA
    # =========================================

    scraper = IkmanScraper()

    data = scraper.scrape()

    # =========================================
    # FILTER DUPLICATES
    # =========================================

    new_data = filter_new_data(data)

    # =========================================
    # SAVE TO DATABASE
    # =========================================

    save_to_db(new_data)

    # =========================================
    # TRANSFORM DATA
    # =========================================

    transform()

    # =========================================
    # EXPORT CSV
    # =========================================

    export_csv()

    print("ETL pipeline completed")

    # =========================================
    # RUN ML PIPELINE
    # =========================================

    success = ml_run()

    if success:
        # =========================================
        # UPDATE LAST RUN
        # =========================================

        update_last_run()

    else:
        print("ML pipeline failed → NOT updating model state")
        return

    print("Pipeline completed successfully")

# =========================================
# CHECK IF JOB SHOULD RUN
# =========================================

def should_run():

    try:

        last_run = get_last_run()

        if last_run is None:
            print("No previous pipeline run found")
            return True

        now = datetime.now()

        difference = now - last_run

        print(f"Last run was {difference.days} days ago")

        return difference >= timedelta(days=30)

    except Exception as e:

        print("Error checking last run:", e)

        return True


# =========================================
# START SCHEDULER
# =========================================

def start_scheduler():

    print("Scheduler started")

    # =========================================
    # RUN IMMEDIATELY IF NEEDED
    # =========================================

    if should_run():
        print("30 days exceeded → running pipeline now")
        job()
    else:
        print("Pipeline already up-to-date")

    # =========================================
    # FUTURE SCHEDULE
    # =========================================

    schedule.every(30).days.do(job)

    while True:

        schedule.run_pending()

        time.sleep(60)