import cherrypy
import json

class Strings:
    exposed = True

    def GET(self,*uri,**params):   #/api/nikoo/hesamali
        string1 = uri[0]
        string2 = uri[1]
        result = False

        if string1 == string2:
             result = True
             message = {"input string1":string1, "input string2":string2, "result":result}
             return message
            # return json.dumps({"input string1":string1, "input string2":string2, "result":result})
        else:
            result = False
            string1_len = len(string1)
            string2_len = len(string2)
            len_longer_string = max(string1_len, string2_len)
            longest_string = max(string1, string2, key=len)

            message = {"input string1":string1, "input string2":string2, "result":result, "longest string":longest_string, "length of longest string":len_longer_string}
            return message
            #return json.dumps({"input string1":string1, "input string2":string2, "result":result, "longest string":longest_string, "length of longest string":len_longer_string})


if __name__ == "__main__":
    conf = {
        '/': {
            'request.dispatch':cherrypy.dispatch.MethodDispatcher()
        }
    }
    cherrypy.quickstart(Strings(),'/',conf)

