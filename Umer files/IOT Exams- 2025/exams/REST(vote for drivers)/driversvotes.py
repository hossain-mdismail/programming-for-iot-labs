import cherrypy
import json


class Drivers:
    exposed = True

    def GET(self, *uri, **params):
        file = open(r"D:\IoTExam\REST\votes\driverOfDay.json")
        dict = json.load(file)
        all_pilots = dict["drivers"]
        total_votes = 0
        votes_of_best_pilot = 0
        for pilot in all_pilots:
            total_votes += pilot["votes"]
            if pilot["votes"] > votes_of_best_pilot:
                votes_of_best_pilot = pilot["votes"]
                best_pilot = pilot["name"]

        perc = votes_of_best_pilot / total_votes * 100
        msg = {"most voted driver": best_pilot, "percentage of votes": perc}
        # the argument for dumps should be always of type dict
        return json.dumps(msg)

    def PUT(self, *uri, **params):
        dict = json.load(open(r"D:\IoTExam\REST\votes\driverOfDay.json"))
        body = json.loads(cherrypy.request.body.read())
        all_pilots = dict["drivers"]
        voted_driver = body["vote"][0]
        found = False

        for pilot_position, pilot in enumerate(all_pilots):
            if pilot["name"] == voted_driver:
                pilot["votes"] = pilot["votes"] + 1
                dict["drivers"][pilot_position] = pilot
                found = True

        if found == False:
            raise cherrypy.HTTPError(404, "wrong name of driver")

        json.dump({"drivers": all_pilots}, open(r"D:\IoTExam\REST\votes\driverOfDay.json",
                             "w"))  # writes the updated dictionary back to the "driverOfDay.json" file, saving the changes
        return json.dumps({"drivers": all_pilots})


if __name__ == '__main__':
    conf = {
        '/': {
            'request.dispatch': cherrypy.dispatch.MethodDispatcher(),
            'tools.sessions.on': True
        }
    }
    cherrypy.tree.mount(Drivers(), '/', conf)

    cherrypy.config.update({'server.socket_host': '0.0.0.0'})
    cherrypy.config.update({'server.socket_port': 8052})
    cherrypy.engine.start()
    cherrypy.engine.block()
