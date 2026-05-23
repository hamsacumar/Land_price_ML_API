from src.pipelines.schedular import start_scheduler
from src.api.predict import app
import uvicorn
import threading


def run_scheduler():
    """
    Run background scheduler
    """
    start_scheduler()


if __name__ == "__main__":

    # =========================
    # START BACKGROUND SCHEDULER
    # =========================
    scheduler_thread = threading.Thread(
        target=run_scheduler,
        daemon=True
    )

    scheduler_thread.start()

    # =========================
    # START FASTAPI SERVER
    # =========================
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000
    )