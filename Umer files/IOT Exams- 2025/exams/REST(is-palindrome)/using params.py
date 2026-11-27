import cherrypy
import json

class palindrome:
    exposed:True

    def Get(self,*uri,**params):
        if "string" not in params:
            return json.dumps({"error":"no input string provided"})
        input_string=params["string"].replace(" ","").lower()
        result= input_string == input_string[::-1]
        msg={"input string":input_string, "Is_palindrome":result}
        return json.dumps(msg)
        