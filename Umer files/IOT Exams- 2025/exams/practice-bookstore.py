import cherrypy

class Booksort:
    exposed = True

    def POST(self):
        data = cherrypy.request.json

        books = data.get("books", [])
        order = data.get("order", "asc")

        reverse = False
        if order == "desc":
            reverse = True

        books.sort(key=lambda x: x[1], reverse=reverse)

        return {"sorted_books": books, "order": order}

if __name__ == "__main__":
    conf = {
        "/": {
            "request.dispatch": cherrypy.dispatch.MethodDispatcher()
        }
    }
    cherrypy.quickstart(Booksort(), "/books/sort", conf)
