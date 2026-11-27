import cherrypy
import json

class Charinstring:
    exposed = True

    def GET(self,*uri,**params):   #api/?string=nikoo&character=k
         string = params["string"]
         char = params["character"]
         result = False
         for i,c in enumerate(string):
             if c == char:
                 result = True
                 return json.dumps({"result": result, "position":i})
         else:
                result = False
                return json.dumps({"message":-1})

if __name__ == '__main__':
    conf = {
        '/': {
            'request.dispatch': cherrypy.dispatch.MethodDispatcher(),
            'tools.sessions.on': True
        }
    }
    cherrypy.tree.mount(Charinstring(), '/', conf)

    cherrypy.config.update({'server.socket_host': '0.0.0.0'})
    cherrypy.config.update({'server.socket_port': 8084})
    cherrypy.engine.start()
    cherrypy.engine.block()