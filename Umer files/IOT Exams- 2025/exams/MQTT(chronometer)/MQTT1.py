# -*- coding: utf-8 -*-
"""
Created on Wed May 31 17:51:47 2023

@author: nikoo
"""
#importing necessary libraries
import json      #for json serialization and deserializations
import time      #for time-related operations
import paho.mqtt.client as PahoMQTT     #for MQTT communication

class Chronometer:    #We define a class Chronometer to encapsulate the chronometer functionality
    def __init__(self, broker_host, broker_port):  #__init__ method serves as a constructor    #The "broker_host" and "broker_port" parameters passed to the constructor,respresent the MQTT broker's hostname and port number. These parameters are used to establish a connection with the MQTT broker later in the code
    #this method initializes the instance variables (running,start_time,end_time)
     self.running = False    #"running" is a boolean variable that indicates whether the chronometer is currently running or not. It is initially set to False to indicate that the chronometer is not ruuning
     self.start_time =0      #"start_time" is a variable that stores the timestamp where the chronometer starts. initially it is set to 0.
     self.end_time = 0       #"end_time" is a variable that stores the timestamp where the chronometer stops. initially it is set to 0. 
     
     self.client = PahoMQTT.Client()    #we creat an instance of MQTT client (mqtt.client()) which establishes the connection between MQTT broker and the application to subscribe to topics, publish messages, receive messages from mqtt broker // client instance can be publisher or subscriber or both of them
     self.client.on_connect = self.on_connect   #assigns the "on_connect" method of chronometer class to the "on_connect" attribute of MQTT broker. It is done to handle the event when the client successfully connects to the MQTT broker.
     self.client.on_message = self.on_message   #assigns the "on_message" method of the chronometer class to the "on_message" attribute of the MQTT broker.It is used to handle the event when a message is received from the broker.
    
     self.client.connect(broker_host, broker_port, 60 )   #establishes a connection between MQTT broker and the client. "60" is keep_alive interval in seconds.
     self.loop_start()    #After connecting, this method starts a background thread that handles the MQTT communication. 
    
    #By setting the on_connect and on_message attributes of the MQTT client and calling the connect() and loop_start() methods, we establish the connection between the MQTT client and broker and set up the necessary event handling mechanisms to interact with the MQTT broker effectively.
    
    
    def on_connect(self, client, userdata, flags, rc):  #on_connect method is called when the MQTT client is successfully connects to the broker. it receives different parameters. rc = connection result code
          print("connected to mqtt broker")
          client.subscribe("/chronometer/start")   #we use "subscribe" method to subscribe to the topics "/chronometer/start" and "chronometer/stop" using the "client" object
          client.subscribe("/chronometer/stop")
        
    
    def on_message(self, client, userdata, msg): #on_message" method is called when a new MQTT message is received
          topic = msg.topic        #the "topic" variable is assigned the value of "msg.topic"
          payload = json.loads(msg.payload.decode())  #the "payload" variable is assigned the deserialized value of "msg.payload". paylod is in JSON format. the "json.loads" function is used to decode the payload from bytes to a python dictionary or list 
          
          if topic == "/chronometer/start":  #the code checks the "topic" value to determine the purpose of the received message.
              self.start_chronometer()       #start_chronometer() method is called
          elif topic == "/chronometer/stop":
              self.stop_chronometer()         #stop_chronometer() method is called
             
    def start_chronometer(self):
        if not self.running:            #this method first checks the value of "self.running" attribute. this attribute indicates whether the chronometer is already running.is it is False it means it is not running currently and can be started
            self.running = True         #if the chronometer is not running the method sets "self.running" to True indicating that the chronometer is started
            self.start_time = time.time()  #Then "self.start_time" attribute is updated with the current timestamp using "time.time()"
            
    
    def stop_chronometer(self):
        if self.running:
            self.running = False
            self.end_time = time.time()
            
            
    def run(self):
        while True:   #the method enters an infinite loop using "while True". This allows the code to run continuously untill explicitly interrupted or terminated.
            if self.running:  #first it checks if the chronometer is running. If it is running it goes to the next step, if not it waits until the next iteration
               current_time = time.time() - self.start_time  #within the running state, the method calculated the current time interval by subtracting the self.start_time from the current time (time.time())
               self.publish_time (current_time)    #the "current_time" is passed to "self.publish_time" method which is responsible for publishing the current time interval to the MQTT broker under the topic "/chronometer/time"
            time.sleep(5)    #After publishing the time, the method pauses for 5 seconds.
            
            
    def publish_time(self, current_time):  #"publish_time" method is responsible for publishing the current time to the MQTT broker. it takes the "current_time" as parameter which represent the elapsed time from starting the chronometer
            message = json.dumps({"time_interval":current_time})   #inside this method, a dictionary is created with a single key-value pair. the key is time_interval and the value is current_time passed to the method. the disctionary is then serialized into a JSON-formatted string using "json.dumps()" //  a dictionary is created to structure the data that will be published as a message. The dictionary is used to store the key-value pair where the key represents the name or identifier of the data, and the value represents the actual value of that data.
            self.client.publish("/chronometer/time", message)     #"self.client.publish" method is called to publish the message to MQTT broker. It takes 2 parameters : the topic to which the message will be published and the message itself. By publishing the message to the specified topic, other MQTT clients subscribed to that topic can receive and process the time interval information.


if __name__ == "__main__":
    chronometer = Chronometer("mqtt_broker_host", 1883)
    chronometer.run()


        

    