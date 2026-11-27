import cherrypy
import json

class CharString:
    
    exposed = True

    def POST(self):
        data = cherrypy.request.json

        string = data.get("string", "")
        character = data.get("character", "")

        if character in string:
            position = string.index(character)
            return { "Character Found" : True , "position" : position}
        else:
            return { "Character Found" : False , "position" : -1}
        
    

if __name__ == "__main__":
	conf = {
			'/' : {"request.dispatch": cherrypy.dispatch.MethodDispatcher()}
		
			}
	cherrypy.quickstart(CharString(), '/position/string', conf)
			

