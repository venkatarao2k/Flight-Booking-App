FROM python
MAINTAINER Venkata Rao
LABEL This is flight booking application
WORKDIR /Flight-Booking-App
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python" ,"app.py"]
