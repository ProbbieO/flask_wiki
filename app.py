from flask import Flask, render_template, request
import wikipedia

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("home.html", title="Wikipedia Search")


@app.route("/about")
def about():
    return render_template("about.html", title="About")


@app.route("/search", methods=["POST"])
def search():
    query = request.form["query"]

    try:
        page = wikipedia.page(query, auto_suggest=False)
        result = {
            "title": page.title,
            "summary": page.summary,
            "url": page.url
        }
        return render_template("results.html", title=page.title, page=result)

    except wikipedia.exceptions.DisambiguationError as e:
        error_message = f"We need a more specific title. Try one of: {e.options}"
        return render_template("home.html", error=error_message, title="Wikipedia Search")

    except wikipedia.exceptions.PageError:
        error_message = "Page not found. Please try again."
        return render_template("home.html", error=error_message, title="Wikipedia Search")


if __name__ == "__main__":
    app.run(debug=True)
