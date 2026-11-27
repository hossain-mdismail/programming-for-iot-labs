import cherrypy
import json

class Palindrome:
    exposed = True
    def GET(self,*uri,**params): #api/abcdcba
        string = uri[0]

        if string == string[::-1]:
            return json.dumps({"message":"it is palindrome"})
        else:
            return json.dumps({"message":"it is not palindrome"})

if __name__ == '__main__':
    conf = {
        '/': {
            'request.dispatch': cherrypy.dispatch.MethodDispatcher(),
            'tools.sessions.on': True
        }
    }
    cherrypy.tree.mount(Palindrome(), '/', conf)

    cherrypy.config.update({'server.socket_host': '0.0.0.0'})
    cherrypy.config.update({'server.socket_port': 8084})
    cherrypy.engine.start()
    cherrypy.engine.block()