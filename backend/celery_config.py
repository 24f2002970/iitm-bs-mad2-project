broker_url= "redis://localhost:6379/0"
result_backend="redis://localhost:6379/1"
Timezone="Asia/kolkata"
broker_connection_retry_on_startup=True


# Celery needs
# 1. Broker -> Message query system
# * Either -> Redis or RabbitMQ (default)
# 2. Result Backend -> where results are stored
# * Usually Redis