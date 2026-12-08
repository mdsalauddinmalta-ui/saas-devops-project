# SaaS DevOps Demo

Educational demonstration for Scenario B: Growing SaaS Start-up.

## Run locally

```sh
pip install -r requirements.txt
python -m unittest discover -v
python app.py
```

Endpoints: `/` and `/health` on port 5000.

## Docker

```sh
docker build -t saas-devops-demo .
docker run --rm -p 5000:5000 saas-devops-demo
```

GitHub Actions compiles the application, runs three tests, builds the Docker image and checks the running container. This is a CI demonstration, not a production deployment. Flask's development server is used only for the demo.

## DevOps Benefits

This project demonstrates how version control,
automated testing and Docker can improve software
delivery. These practices reduce manual errors,
improve teamwork and support consistent environments.
