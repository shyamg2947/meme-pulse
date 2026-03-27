from apscheduler.schedulers.background import BackgroundScheduler
from app.service.analytics_service import collect_and_analyse

scheduler = BackgroundScheduler()
scheduler.add_job(collect_and_analyse, "interval", minutes=30)

def start_scheduler():
    scheduler.start()
    print("⏰ Scheduler running — collecting every 30 mins")