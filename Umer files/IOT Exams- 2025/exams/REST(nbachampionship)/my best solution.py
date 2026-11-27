import cherrypy
import json

class nba:
    exposed = True

    def Get(self,*uri,**params):  #params: team_name=Dallas&result_type=min
        
        dict = json.load(open"nba.json")
        all_teams = dict["teams"]
        chosen_team = params["team_name"]
        found = False
        team_data = None
        
        for team in all_teams:
            if chosen_team == team["name"]:
                team_data = team
                found = True

        if found == False:
            raise cherrypy.HTTPError("chosen team does not exist") 


        result_type = params["result_type"]
        points = team_data["points"]

        if result_type == "min":
            result = min(points)
        elif result_type == "max":
            result = max (points)
        elif result_type == "average":
            result = sum(points)/len(points)

        team_dict = {"team":chosen_team,"result":result}
        return json.dumps(team_dict)            


