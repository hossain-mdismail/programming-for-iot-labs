import paho.mqtt.client as mqtt
import json
import time

class Chronometer:

    def __init__(self, id, sub_topic1, sub_topic2, pub_topic, broker, port):
        self.id = id
        self.sub_topic1 = sub_topic1
        self.sub_topic2 = sub_topic2
        self.pub_topic = pub_topic
        self.broker = broker
        self. port = port

        self.client = mqtt.client(self.id)
        self.client.on_connect = self.myOnConnect
        self.client.on_message = self.myOnMessage

        self.start_time = None

    def start(self):
        self.client.connect(self.broker, self.port)
        self.client.loop_start()
        self.client.subscribe(self.sub_topic1 , 2)
        self.client.subscribe(self.sub_topic2 , 2)

    def myOnConnect(self, client, userdata, flags, rc):
        if rc == 0:
            print("connection successful")
        else:
            print(f"connection failed with result code {rc}")

    def myOnMessage(self, client, userdata, msg):
        topic = msg.topic
        if topic == self.sub_topic1:
            self.start_time = time.time()
        elif topic == self.sub_topic2:
            self.start_time = None

    def publishevery5sec(self):
        if self.start_time is not None:
            while True:
                current_time = time.time()
                time_interval = current_time - self.start_time
                result = json.dumps({"time interval":time_interval})
                self.client.publish(self.pub_topic, result)
                time.sleep(5)

if __name__ == "__main__":
    chronometer = Chronometer(id ="chrono", sub_topic1="/chronometer/start", sub_topic2 = "/chronometer/stop", pub_topic = "/chronometer/time", broker = "127.0.0.1", port=1883 )
    chronometer.start()


