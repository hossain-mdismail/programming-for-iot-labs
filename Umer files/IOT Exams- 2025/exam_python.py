import paho.mqtt.client as pmqtt
import json
import time
from functools import reduce

class Temp():

    def __init__(self, id_, borker, port):

        self.borker = borker
        self.port = port
        self.id_ = id_

        self.list_temp = list()

        self.mym = pmqtt.Client(self.id_, False)

        self.mym.on_connect = (lambda paho_mqtt, userdata, flags, rc: print(f"Connect with {rc}"))
        self.mym.on_message = self.notify
        self.start()
        self.mym.subscribe("/tiot/home/temp", 2)
        self.loop_temp()

    def start(self):
        self.mym.connect(self.borker, self.port)
        self.mym.loop_start()

    def notify(self, phao_mqtt, userdata, msg):
        payload = json.loads(msg.payload)
        self.list_temp.append(float(payload["e"][0]["v"])) #continua a fare append 

    def loop_temp(self):
        while True:
            if len(self.list_temp) > 0:
                media = reduce((lambda a, b: a+b), self.list_temp)/len(self.list_temp)
                my_dict = { "bn":"Service",
                            "e":[{"n":"media_temperature", "t":time.time(), "v":media, "u":"C"}]}
                self.mym.publish("/tiot/home/temp/avg", json.dumps(my_dict))
                self.list_temp = list()
            time.sleep(30) #5*60  #il publish aspetta ma il notify continua a fare append

if __name__ == "__main__":
    service = Temp("Service_tiot", "test.mosquitto.org", 1883)