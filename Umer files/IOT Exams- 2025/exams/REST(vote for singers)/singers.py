import cherrypy
import json


class Singers:
    exposed = True

    def Put(self, *uri, **params):
        dict = json.load(open("votes.json"))
        body = json.loads(cherrypy.request.body.read())
        voted_singers = body["votes"]
        all_singers = dict["singers"]
        found = False

        for voted_singer in voted_singers:
            for singer_position, singer in enumerate(all_singers):
                if singer["name"] == voted_singer:
                    singer["votes"] = singer["votes"] + 1
                    dict["singers"][singer_position] = singer #it updates list of singers at a specific position[singer_position] with the information of a specific 'singer'. it replaces the existing dictionary at that position with the new 'singer' dictionary
                    found = True
        if found == False:
            raise cherrypy.HTTPError(404,"singer name not exist")

        #the dictionary about all_singers is updated above. Now in this line we write the updated dictionary in the json file we had.
        json.dump(dict, open("votes.json", "w"))
        #json.dump({"singers":all_singers}, open("votes.json","w"))


        return json.dumps(dict)
        #return json.dumps({"singers":all_singers})
    


if __name__ == '__main__':
    conf = {
        '/': {
            'request.dispatch': cherrypy.dispatch.MethodDispatcher(),
            'tools.sessions.on': True
        }
    }
    cherrypy.tree.mount(Singers(), '/', conf)

    cherrypy.config.update({'server.socket_host': '0.0.0.0'})
    cherrypy.config.update({'server.socket_port': 8052})
    cherrypy.engine.start()
    cherrypy.engine.block()
