import cherrypy
import json

class comparestrings:
    exposed=True

    def Get(self,*uri,**params):
        string1=params["string1"]
        string2=params["string2"]
        if string1 == string2:
            result=True
            return json.dumps({"string1":string1,"string2":string2,"result":result})
        else:
            result = False
            longest_string=max(string1,string2,key=len)
            length=len(longest_string)
            return json.dumps({"string1":string1,"string2":string2,"result":result,"langest_string":longest_string,"length of longest string":length})