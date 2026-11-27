# -*- coding: utf-8 -*-
"""
Created on Sun Jun 11 19:57:41 2023

@author: nikoo
"""

import cherrypy
import json


class NBAresultsservice:
    def __init__(self):
        self.data = None   #in the constructor __init__, we initialize the data attribute as None
        self.load_data()   #then we call load_data() method to load the NBA championship data from the 'nba.json' 
        
    def load_data(self):     #load_data() method is responsible for loading the NBA championship data from nba.json file and assigning it to the self.data attribute.
        with open ('nba.json', 'r') as file     #inside the method we use a context manager 'with open (...) as file' to open the nba.json file. the file is opened in read mode 'r' 
        self.data = json.load(file)    #json.load() function is used to load the jason data from the file. it takes the file object as an argument and returns a python object representing the JSON data. The loaded json data is assigned to self.data attribute// 'with open (....)as file' context manager ensures that the file is properly closed after reading, regardless of whether an exception occured 
        
        
    @cherrypy.expose   #this decorator is used to expose the Get method as an HTTP endpoint. it allows it to be accessible through and HTTP Get request
    @cherrypy.tools.json._out()    #this decorator is used to indicate that the method should return the response in json format. It automatically serializes the the response into Json.
    def Get(self, team = None, result_type = None):   #team and result_type can be provided as QUERY PARAMETERS in the URL when making a Get request to endpoint
        if not team or not result_type:
            return {'error':'missing required parameters.'}
      
        team_data = None
        for t in self.data ['teams']:    #for loop iterate over each team 't' in the 'teams' list of 'self.data'
              if t['name'] == team:    #inside the loop, we check if the 'name' attribute of the cuurent team matches the provided 'team' parameter. 
                   team_data = t        #if there is a match, we assign the current team to 'team_data' and break out of the loop
                   break
        if team_data is None:
              return {'error':'team not found'}
        points = team_data.get('points', [])  #if the team is found, the method retrieves the 'points' list for that team. if the 'points' key doen's exist assigns an empty list to 'points'    
                
            
#based on the result_type parameter the method calculates maximum,minimum, or the average of the 'points' list.
        if result_type == 'max':
            result = max('points')
        elif result_type == 'min':
            result = min('points')
        elif result_type == 'average':
            result = sum('points')/len('points')
        else:
            return {'error':'invalid result_type. choose max, min, or average'}
        return{'team':team, 'result':result}   #we construct and return a JSON response containing the team and calculated value. we use a dictionary that has two key-value pairs.//the constructed distionary is then returned as the response from the Get method
            #By returning a dictionary object, the CherryPy framework automatically serializes it into JSON format before sending the response to the client.
 
    if __name__ == '__main__':
    cherrypy.quickstart(NBAResultsService())      
    
        