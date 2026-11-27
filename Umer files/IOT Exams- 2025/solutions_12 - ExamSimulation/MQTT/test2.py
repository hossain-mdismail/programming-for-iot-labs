import paho.mqtt.client as mqtt
import json
import time

class IOT:
    def __init__(self):
        # Initialize the client here so it's available to all methods
        self.client = mqtt.Client("Client1")

    def on_connect(self, client, userdata, flags, rc):
        # Proper callback signature is required
        print("Connected with result code " + str(rc))
        # It is best practice to subscribe inside on_connect
        client.subscribe("Sensor/light")

    def on_message(self, client, userdata, message):
        # 1. Decode bytes to string, then parse JSON
        msg = json.loads(message.payload.decode("utf-8"))
        
        # 2. Extract value (using the key from your example)
        room_light = msg.get("natural light", 0)
        need_light = 100 - room_light
        
        # 3. Create payload correctly
        # Don't manually build the string; create a dict and dump it
        result_dict = {"led_lumen": need_light}
        result_json = json.dumps(result_dict)
        
        # 4. Publish to a clean topic
        self.client.publish("Actuator/led", result_json)
        print(f"Sent {need_light} lm to actuator")

    def start(self):
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        
        self.client.connect("test.mosquitto.org", 1883)
        
        # loop_forever is usually safer for simple scripts to keep them alive
        self.client.loop_forever()

if __name__ == "__main__":
    # Create the instance and start it
    my_iot = IOT()
    my_iot.start()