import json
from datetime import datetime

class DeviceManager:
    def __init__(self, file_path = "catalog.json"):
        self.file_path = file_path
        with open(self.file_path, "r") as file:
            self.catalog = json.load(file)   # json file loaded into self.catalog
    
    def searchByName(self):
        user_input_name = input("Enter the desired Device Name: ").strip()
        devices_list = self.catalog.get("devicesList", [])
        
        devices_found = [dev for dev in devices_list if dev.get("deviceName") == user_input_name]
        
        if devices_found:
            print("\nFound Devices:")
            print(json.dumps(devices_found, indent = 2))
        else:
            print("No Devices found with that name.")
            
    
    def searchById(self):
        user_input_id = input("Enter the desired Device ID:").strip()
        devices_list = self.catalog.get("devicesList",[])
        
        devices_found = [dev for dev in devices_list if dev.get("deviceID" == user_input_id)]
        if devices_found:
            print("\nFound Devices with that service:")
            print(json.dumps(devices_found, indent = 2))
        else:
            print("No Devices Found offering that services.")
            
        
    
    def printAll(self):
        print("\n=== FULL CATALOG ===")
        print(json.dumps(self.catalog, indent=2))



    def insertDevice(self):
        user_input_id=input("Enter the new Device ID: ")
        devices_list=self.catalog["devicesList"]
        found=False
        for device in devices_list:
            if device["deviceID"]==user_input_id:
                found=True
                break
        if found:
            print("The ID inserted already exists. Please check for adding a new device")
        else:
            user_input_name=input("Please enter the Device Name:")
            #available_services
            available_services=[]
            while True:
                service_to_enter=input("Please add the serviceName available. When finish type 'ok' ")
                if service_to_enter=="ok":
                    break
                else:
                    available_services.append(service_to_enter)
            # other code for the other attributes of the device
            #
            #
            #
            device_dict={"deviceName":user_input_name,"deviceID":user_input_id,"availableServices":available_services}
            self.catalog["devicesList"].append(device_dict)
            json.dump(self.catalog,open('catalog.json','w'))
        




    
if __name__ == "__main__":
    device_manager_instance = DeviceManager()
    
    available_actions_message = """
The available actions are:
 'sName'  : Search by name
 'sId'    : Search by ID
 'sSrv'   : Search by service
 'sMeas'  : Search by measure type
 'insert' : Insert or update a device
 'print'  : Print full catalog
 'e'      : Save and exit
"""
    print("Hello, welcome to the Device Manager.")
    
    while True:
        print(available_actions_message)
        user_input = input("Please enter the action to be performed: ").strip()
        
        if user_input == "sName":
            device_manager_instance.searchByName()
        elif user_input == "sId":
            device_manager_instance.searchById()
        elif user_input == "sSrv":
            device_manager_instance.searchByService()
        elif user_input == "sMeas":
            device_manager_instance.searchByMeasureType()
        elif user_input == "insert":
            device_manager_instance.insertDevice()
        elif user_input == "print":
            device_manager_instance.printAll()
        elif user_input in ("e", "exit"):
            device_manager_instance.saveCatalog()
            print("Catalog saved. Goodbye!")
            break
        else:
            print("Invalid option, please try again.")
        
