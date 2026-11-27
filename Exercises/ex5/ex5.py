from datetime import datetime

class TemperatureSensor:
    def __init__(self,sensorName:str, sensorID, yearFabrication:int, isCalibrated: bool) -> None:
        self.sensor_name = sensorName
        self.sensor_id = sensorID
        self.year_fabrication = int(yearFabrication)
        self.is_calibrated = isCalibrated
        self.measurements: list[float] = []  # Attribute to store the numbers
    
    def show_sensorInfo(self):
        print(f"sensor name: {self.sensor_name}")
        print(f"sensor ID: {self.sensor_id}")
        print(f"year-of-fabrication: {self.year_fabrication}")
    
    def age(self) -> int:
        current_year = datetime.now().year
        sensor_age = current_year - self.year_fabrication
        print(f"Sensor Age: {sensor_age} years")
        return sensor_age
        
    def save(self, filename = "sensor1.txt") -> None:
        with open (filename, "w") as file:
            file.write(f"{self.sensor_name}, {self.sensor_id},{self.year_fabrication}\n")   
        
    def checkCalibrated(self) -> bool:
        if self.is_calibrated:
            print("the sensor is calibrated!")
        else:
            print("sensor is Not calibrated!")
        return self.is_calibrated
  
 # --- New Methods for Exercise 4 ---
    def read_measurements(self, filename: str) -> None:
        with open(filename,"r") as file:
            content = file.read().strip() # this will remove leading and tailing spaces and newlines-also generate a list of string
            #convert list of string to floats using list comprehension
        self.measurements = [float(val.strip()) for val in content.split(",") if val.strip()]
        #return self.measurements

    def get_average(self) -> float:
        """ Returns the avg of the measirements"""
        if not self.measurements:
            return 0.0
        return sum(self.measurements) / len(self.measurements)

    def get_max(self) -> float:
        if not self.measurements:
            return 0.0
        return max(self.measurements)
    
    def get_min(self) -> float:
        if not self.measurements:
            return 0.0
        return min(self.measurements)
    
# <--------ex5: sensor attribute dictionary -------->
    def asDictionary(self) -> dict:
        sensor_dict = {
            "sensorID": self.sensor_id,
            "sensorName": self.sensor_name,
            "yearFabrication": self.year_fabrication,
            "measurements":self.measurements,
        }
        print(sensor_dict)
        return sensor_dict
        

#Test case:  
if __name__ == "__main__":
    # Taking user inputs dynamically
    sensor_name = input("Enter sensor name: ")
    sensor_id = input("Enter sensor ID: ")
    year_fabrication = int(input("Enter year of fabrication: "))
    
    calibrated_input = input("Is the sensor calibrated? (true/false): ").strip().lower()
    isCalibrated = calibrated_input in ("true","yes","y","1")
    filename = "sensor1Measurements.txt"
    
    # Instantiating the class
    sensor1 = TemperatureSensor(sensor_name, sensor_id, year_fabrication,isCalibrated)
    
    # Calling class methods
    sensor1.show_sensorInfo()
    sensor1.age()
    sensor1.save()
    sensor1.checkCalibrated()
    sensor1.read_measurements(filename)
    sensor1.asDictionary()
    #  Verify values and statistics
    print(f"Sensor Name: {sensor1.sensor_name}")
    print(f"Measurements: {sensor1.measurements}")
    print(f"Average: {sensor1.get_average()}")
    print(f"Maximum: {sensor1.get_max()}")
    print(f"Minimum: {sensor1.get_min()}")