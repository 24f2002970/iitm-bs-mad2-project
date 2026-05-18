from flask import Flask
from flask_caching import Cache
from application.config import LocalDevlopmentConfig
from application.models import db
from application.security import jwt
from resources import api_bp, celery_bp
from resources.auth_resource import auth_bp
from flask_cors import CORS
from application.celery_init import celery_init_app
from celery.schedules import crontab
from application import tasks ## need to import then only our celery autodiscover can know the tasks
from application.tasks import monthly_report, generate_msg
from application.caching import cache


cache_config= {
    "DEBUG":True,
    "CACHE_TYPE":"RedisCache",
    "CACHE_DEFAULT_TIMEOUT":50, # second
    "CACHE_REDIS_URL":"redis://127.0.0.1:6379/0"
}

app=None

def create_app():

  app= Flask(__name__)


  # register api blueprint
  app.register_blueprint(auth_bp)
  app.register_blueprint(api_bp)
  app.register_blueprint(celery_bp)


  CORS(app, origins="*") # origins="*" means all the origin is allow this is not ideal

  # add aplication config
  app.config.from_object(LocalDevlopmentConfig)

  # initial database
  db.init_app(app)

  # initialize jwt security
  jwt.init_app(app)
  
  # caching
  app.config.from_mapping(cache_config)

  return app

app= create_app()
celery= celery_init_app(app)
celery.autodiscover_tasks()

cache.init_app(app)

# from resources.auth_resource import *

@celery.on_after_finalize.connect
def setup_periodic_tasks(sender, **kwargs):
  # Task 1
  sender.add_periodic_task(
    crontab(minute="*/2"), # means you are gonna trigger this task in very two min
    monthly_report.s(),
    name="monthly report every 2 min"
  )

  # Task 2
  sender.add_periodic_task(
    crontab(minute="*/2"),
    generate_msg.s(),
    name="generate msg every 2 min"
  )

# for every first day of month -> 0 0 1 * *




if __name__=="__main__":
  app.run()

