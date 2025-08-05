FROM python:3.8-alpine

LABEL "channel"="pytest"
LABEL "creator"="abraslik"

WORKDIR /usr/tmp/pytest
COPY . .
RUN apk update && apk upgrade && add bash

RUN pip3 install -r requirements.txt

CMD pytest -s -v tests/*
