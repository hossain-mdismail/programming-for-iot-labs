import paho.mqtt.client as mqtt
import json

class Controller:
    def __init__(self, id, sub_topic, pub_topic ,broker, port):

        self.broker = broker
        self.port = port
        self.sub_topic = sub_topic
        self.pub_topic = pub_topic
        self.id = id
        self.mqtt_client = mqtt.client(self.id)

        self.mqtt_client.on_connect = self.myOnConnect
        self.mqtt_client.on_message = self.myOnMessage

    def start(self):
        self.mqtt_client.connect(self.broker, self.port)
        self.mqtt_client.loop_start()
        self.mqtt_client.subscribe(self.sub_topic, qos=2)


    def myOnConnect(self, client, userdata, flags, rc):
        print("connected to broker")


    def myOnMessage(self, client, userdata, msg):
        message = json.loads(msg.payload)
        illumination = message ["ilum"]
        needed_light = 100 - illumination
        result = json.dumps({"needed_light":needed_light})
        self.mqtt_client.publish(self.pub_topic, result)


controller=Controller(id = "control1" , sub_topic = "light_sensor/11" , pub_topic = "actuator/12", broker = "127.0.0.1" , port = 1883)
controller.run()







