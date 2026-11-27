

Import cherrypy
Import json

class Booksort(object):

	def sort(self):


		data = cherrypy.request.json

		books = data.get("Books",[])

		order = data.get("Books","asc")
		
		reverse = False

		if order == "desc":
			reverse = True
       
		books.sort(key= lamba x:x[1], reverse = reverse) # type: ignore

		return {  "sorted_book" : books, "Order" : order}


if __name__ == "__main__":

	cherrypy.quickstart(Booksort())
        
    
    
