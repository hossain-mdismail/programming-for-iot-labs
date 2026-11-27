import cherrypy
import json
import time

class Chronometer:
    exposed = True

    def __init__(self):

        self.start_time = None

    def GET(self,*uri,**param):

        uri_command = uri[0]
        if uri_command == "start":
            self.start_time = time.time()
        elif uri_command == "stop":
            self.start_time = None
        elif uri_command == "interval":
            if self.start_time != None:
                current_time = time.time() - self.start_time
                return json.dumps({"time interval":current_time})
            else:
                raise cherrypy.HTTPError(500, "chronometer is not running")

if __name__ == '__main__':
    conf = {
        '/': {
            'request.dispatch': cherrypy.dispatch.MethodDispatcher(),
            'tools.sessions.on': True
        }
    }
    cherrypy.tree.mount(Chronometer(), '/', conf)

    cherrypy.config.update({'server.socket_host': '0.0.0.0'})
    cherrypy.config.update({'server.socket_port': 8086})
    cherrypy.engine.start()
    cherrypy.engine.block()
