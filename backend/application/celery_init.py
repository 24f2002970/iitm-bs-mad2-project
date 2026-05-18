# direclty taken from documentation of the celery ;; this is lly how we initilize diff kind of config eg model init or cor init etc so on 
from celery import Celery, Task


def celery_init_app(app):
    class FlaskTask(Task):
        def __call__(self, *args:object, **kwargs:object):
            with app.app_context():
                return self.run(*args, **kwargs)
            
    
    celery_app= Celery(app.name, task_cls=FlaskTask)
    celery_app.config_from_object('celery_config')
    celery_app.set_default()
    app.extensions["celery"]= celery_app
    return celery_app


# what we need to note is line number 10 ;; it tell us , very similar app.config.from_object;; so where this config is coming from 'the file "celery_config" ' from root folder
# now we are gonna use this celery app at diff places