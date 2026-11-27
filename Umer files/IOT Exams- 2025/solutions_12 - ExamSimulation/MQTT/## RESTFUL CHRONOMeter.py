## RESTFUL CHRONOMeter


import cherrypy
import time
import json

class Chronometer(object):
    exposed = True

    def __init__(self):
        # Memory variables (Internal state)
        self.start_time = None
        self.is_running = False

    def PUT(self, *uri):
        # 1. Start Functionality
        if uri[0] == "start":
            self.start_time = time.time()
            self.is_running = True
            return json.dumps({"status": "Chronometer started"})
        
        # 2. Stop Functionality
        elif uri[0] == "stop":
            self.is_running = False
            self.start_time = None
            return json.dumps({"status": "Chronometer stopped"})

    def GET(self, *uri):
        # 3. Retrieve Interval (Input 3)
        if uri[0] == "status":
            if self.is_running:
                elapsed = int(time.time() - self.start_time)
                return json.dumps({"elapsed_time": elapsed, "unit": "seconds"})
            else:
                # Return error if called while not running
                raise cherrypy.HTTPError(400, "Error: Chronometer is not running")

if __name__ == '__main__':
    conf = {
        '/': {
            'request.dispatch': cherrypy.dispatch.MethodDispatcher(),
        }
    }
    cherrypy.tree.mount(Chronometer(), '/', conf)
    cherrypy.engine.start()
    cherrypy.engine.block()
    
    
    
    
    import cherrypy
import json


class NBC:

    exposed = True

    def __init__(self):
        
        with open('filename', 'r') as f:
            self.catalog = json.load(f)

    def GET(self, *uri, **params):

        if len(uri) > 0:
            target_name = uri[0]
        else:
            raise cherrypy.HTTPRrror(400, "Team is missing")

        operation = params.get("type", "avg")

        for i in self.catalog["teams"]:
            if i["name"] == target_name:
                points = i["points"]

                if operation == "max":
                    res = max(points)
                elif operation == "max":
                    res = min(points)
                elif operation == "avg":
                    res = sum(points)/len(points)
                
                return json.dumps({ "team" : i['name'],
                                   "operation" : operation,
                                    "score/value" : res
                })

        raise cherrypy.HTTPError(400, "no team found")


