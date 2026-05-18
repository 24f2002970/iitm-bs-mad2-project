## `python3 -m scripts.seeds` -> for loading dummy data

## Install node in Ubuntu;; go
`https://github.com/nvm-sh/nvm` ;; then `nvm install node`

## npm -> node package manager
## nvm -> node version manager

# for celery **prerequisites**
-> **WSL** with Ubuntu (Refer to the installation guide if needed)
-> **python3** and **pip**
-> **Redis**


## we have to intall celery with extension of **redis** by pip
`pip3 install celery[Redis]`
* after that we want to update our requirements.txt automatically -> `pip3 freeze > requirements.txt`

* now we have dependencies of celery


## for opening a file in wsl -> go to that file and -> `shift + n+ right-click` or `shift+righ_click` -> there is option called -> open in inex terminal;; or another method is you can open ubantu (which open linex terminal directly)

## steps1: create and activate venv

## steps2: Install dependencies
`pip3 install -r requirements.txt

## steps3: start Redis server
Ensure Redis is installed and start the Redis server:
```
sudo service redis-server start # use it if you want to run redis in background
or
redis-server # use it if you want to run redis in terminal
``` But don't use both bz redis can run only one port 6379

* to check if redis is running:
`redis-cli ping # should return "PONG"`

```

## **Step-4 : Start Celery Worker** (note celery is installed in virtual env , so you must be in venv)
``` bash
cd backend # Ensure you are in the backend directly
celery -A app.celery worker --loglevel=info
``` 
* think how it is working -> first has to know that we are running celery app and '-A' mean what celery app you want to run -> "app.celery" (this refer to that celery app which we created in app.py) -> and 'worker' means we are tring to invoke worker of the celery for do the tasks ;; and at the end we have to log everythings so for that we have 'loglevel-info'

## **Step 5: Start Celery Beat**
``` bash
celery -A app.celery beat --loglevel=info
```

## **Step 6: Start Flask application**
`python3 app.py`



## **Step 9: Install and start MailHog**
```
https://gist.github.com/dipenparmar12/4e6cd50d8d1303d5e914742f62659116
To start the MailHog run:

~/go/bin/MailHog
```

* note ;; You need Go 1.21 or newer (recommended: 1.22+) -> `https://go.dev/dl/`
```
wget https://go.dev/dl/go1.22.3.linux-amd64.tar.gz
sudo rm -rf /usr/local/go
sudo tar -C /usr/local -xzf go1.22.3.linux-amd64.tar.gz
```

## Stopping Services
* To stop the services
```
sudo snap install go --classic

go version

ls ~/go/bin

now run it -> ~/go/bin/MailHog
```

## want to restart the redis
``` 
sudo systemctl restart redis-server
```





## create one more terminal for redis-server run -> `redis-server` if you have gotten error -> `sudo system redis-server close` (here we are trying to close redis server programmatically )


## Conclusion
Following these steps ensures that your Vue3JS + Flask application with Celery is running smoothly within WSL. Ensure all services are started before using the application for proper functionality.



## Caching the front page

* Install flask caching
`pip install flask flask-caching redis`

`sudo apt install redis-server`
`redis-server`
`redis-cli` give you server code ;; at which server it is running

* for redis shutdown
`redis-cli shutdown`

* `sudo systemctl status redis` # check status


## I used Flask-RESTX (automatic Swagger generation) to make api yaml file.
steps:

* `pip3 install flask-restx from flask_restx import Api, Resource`
* `api = Api(app, title="Hospital API", version="1.0")` # Automatically generates Swagger UI + YAML

* * go to `http://localhost:5000/swagger.json`
* * save -> `swagger.json`

* now convert this json file to yaml
* `pip3 install pyyaml`

```
python3 - <<EOF
import json, yaml
data = json.load(open("swagger.json"))
yaml.dump(data, open("api.yaml", "w"), sort_keys=False)
EOF
```
