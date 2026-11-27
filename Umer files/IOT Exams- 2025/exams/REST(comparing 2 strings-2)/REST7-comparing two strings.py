# -*- coding: utf-8 -*-
"""
Created on Sun Jun 11 23:17:04 2023

@author: nikoo
"""

import cherrypy
import json

class Stringchecker:
    exposed = True
    
    def get(self, *uri, **params):
        string1 = params["string1"]
        string2 = params["string2"]
           
        if string1 is None or string2 is None:
            return{'error':'missing required parameters'}
        
        
        equal_chars = ''   #it initializes an empty string 'equal_chars' to store the equal characters found 
        min_length = min (len(string1), len(string2))   #min_length is assigned the minimum length between string1 and string2 . This ensures that we only iterate up to the length of the shorter string to avoid index out of range errors.
        
        for i in range(min_length):    #this for loop iterates i from 0 to min_length-1
            if string1[i] == string2[i]:   #it compares the characters at index i in string1 and string2
                equal_chars += string1[i]  #if the characters are equal it appends the character to the equal_chars string using += operator
            else:
                break
        # equal_chars = self.find_equal_chars(string1, string2)   #we call 'find_equal_chars' method to find the longest common substring of equal chars in the two input strings.   
        
        
        if equal_chars:   #if 'equal_chars' is not empty it means that there is a common substring of equal characters
            return{'equal_substring':equal_chars, 'num_equal_chars':len(equal_chars)}
        else:
            return{'result':'strings are diffenet'}
        
     
        
if __name__ == '__main__':
    conf={
        '/':{
            'request.dispatch':cherrypy.dispatch.MethodDispatcher()
        }
    }
    cherrypy.quickstart(Stringchecker(),'/',conf)

    