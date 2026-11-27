import datetime
import paho.mqtt.client as mqtt
import time
import json


class Client:
    def __init__(self, id, topic, broker, port):
        self.broker = broker
        self.port = port
        self.id = id
        self.topic = topic
        self.mqtt_client = mqtt.Client(self.id)

        self.mqtt_client.on_connect = self.myOnConnect
        self.mqtt_client.on_message = self.myOnMessage

        self.info_today = None

        # instead of always reading from file, it keeps info_yesterday updated and also stores the values in the file
        self.info_yesterday = None

    def start(self):
        self.mqtt_client.connect(self.broker, self.port)
        self.mqtt_client.loop_start()
        self.mqtt_client.subscribe(self.topic, 2)

    def myOnConnect(self, client, userdata, flags, rc):
        print("Connected to broker 127.0.0.1")

    def myOnMessage(self, client, userdata, message):
        msg = json.loads(message.payload)

        # the first time
        if self.info_today is None:
            self.info_today = msg

        else:
            # when it's not the first time and we have just got a message, it means that
            # now, the info_today contains the update values of the last time.
            # so instead of reading the last updated value from the json file, we can use info_today to have the past values
            # when we read the past values from the info today and put it as the last updated value (stored it inside the yesterday info)
            # we can now put message inside the info_today
            self.info_yesterday = self.info_today
            self.info_today = msg

        # diesel_dict = msg["Diesel"]
        # price = diesel_dict["price"]

        for key in msg:  # key could be "Diesel" or "Gasoline or "timestamp"
            if key != "timestamp":
                fuel_y = self.info_yesterday[key]
                fuel_price_yesterday = fuel_y["price"]

                fuel_t = self.info_today[key]
                fuel_price_today = fuel_t["price"]

                diff = abs(fuel_price_yesterday - fuel_price_today)

                # if the key exists in the dictionary

                msg[key].update({"difference": diff})

        json.dump(msg, open("result.json","w"))

        result = json.dumps(msg)
        print(result)

        # self.mqtt_client.publish(self.topic, result)


client = Client("gas4", "grps", "127.0.0.1", 1883)
client.run()