from datetime import datetime

class TemperatureSensor:
    def __init__(self,sensorName:str, sensorID, yearFabrication:int) -> None:
        self.sensor_name = sensorName
        self.sensor_id = sensorID
        self.year_fabrication = int(yearFabrication)
    
    def show_sensorInfo(self):
        print(f"sensor name: {self.sensor_name}")
        print(f"sensor ID: {self.sensor_id}")
        print(f"year of fabrication: {self.year_fabrication}")
    
    def age(self):
        current_year = datetime.now().year
        sensor_age = current_year - self.year_fabrication
        print(f"Sensor Age: {sensor_age} years")
        return sensor_age
        
    def save(self, filename = "sensor1.txt"):
        with open (filename, "w") as file:
            file.write(f"{self.sensor_name}, {self.sensor_id},{self.year_fabrication}\n")   
        
if __name__ == "__main__":
    # Taking user inputs dynamically
    sensorName = input("Enter sensor name: ")
    sensorID = input("Enter sensor ID: ")
    yearFabrication = int(input("Enter year of fabrication: "))
    
    # Instantiating the class
    sensor1 = TemperatureSensor(sensorName, sensorID, yearFabrication)
    
    # Calling class methods
    sensor1.show_sensorInfo()
    sensor1.age()
    sensor1.save()