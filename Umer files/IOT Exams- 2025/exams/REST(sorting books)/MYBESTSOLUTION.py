import cherrypy
import json

class sortingbooks:
    exposed = True

    def GET(self,*uri,**params): #uri : book1/1990/book2/2000/book3/1998
                                 #params : order=ascending OR order=descending OR nothing
        
        order = params["order"]
        if "order" not in params:
            reverse = False
        elif order == "ascending":
            reverse = False
        elif order == "descending":
            reverse = True


        uri_length = len(uri)
        booklist =[]

        for i in range(0, uri_length, 2):
            book = uri[i]
            year = uri[i+1]
            booklist.append({"book":book,"year":year})

        booklist.sort(key=lambda x: x ["year"], reverse = reverse) 

        booklist_dict = {"books":booklist}  
        return json.dumps(booklist_dict)           




