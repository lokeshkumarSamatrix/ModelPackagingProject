# start from an official python image

FROM python:3.9-slim

# set the working directory

WORKDIR /app

# Copy app code into the container

COPY app.py /app/
COPY model_rf/ /app/model_rf/
COPY requirements.txt /app/

# install Dependencies

RUN pip install -r requirements.txt

# run the flask app

CMD ["python", "app.py"]