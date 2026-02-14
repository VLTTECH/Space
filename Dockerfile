FROM python:3.7
COPY . /app
RUN apt-get update -y
RUN apt install -y libsm6 libxext6
RUN apt update
RUN pip install pyglview
RUN apt install -y libgl1-mesa-glx
RUN pip install flask && pip install opencv-contrib-python
WORKDIR /app
CMD python novo.py
EXPOSE 5000

