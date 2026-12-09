import uuid

from flask import Flask, redirect, render_template, request, session, url_for

from case_generator import generate_case, jobs, suspects

app = Flask(__name__)
app.secret_key = "71dd7d58a5013c6d924d8262aaede597561943e53f49cc22191f0521350be06b"

GAMES = {}


@app.route("/")
def index():  # put application's code here
    return render_template("index.html", suspects=suspects, jobs=jobs)


@app.route("/start", methods=["POST"])
def start():
    case = generate_case()
    gameid = str(uuid.uuid4())
    print(case)

    GAMES[gameid] = {
        "case": case,
        "notebook": [],
        "questions_left": 12,
        "won": False,
        "accusation": None,
        "witness": None,
    }
    session["gameid"] = gameid
    
    if session.get("is_made"):
        session["is_made"] = False

    return redirect(url_for("play"))


@app.route("/play")
def play():
    gameid = session.get("gameid")
    game = GAMES.get(gameid)

    if game is None:
        return redirect(url_for("start"))

    return render_template(
        "play.html",
        item=game["case"]["setting"]["item"],
        location=game["case"]["setting"]["location"],
        event=game["case"]["setting"]["event"],
        time=game["case"]["setting"]["time"],
        suspects=suspects,
        notebook=game["notebook"],
        questions=game["case"]["dialogue"],
        jobs=jobs,
        suspect_chosen=request.args.get("suspect"),
        answer=request.args.get("answer"),
        is_made=session.get("is_made", False),
        questions_left=game["questions_left"],
    )


@app.route("/ask", methods=["POST"])
def ask():
    gameid = session.get("gameid")
    game = GAMES.get(gameid)
    already_made = False

    if game is None:
        return redirect(url_for("start"))

    if game["questions_left"] <= 0:
        return redirect(url_for("play"))
    else:
        if request.form.get("suspect") is None:
            return redirect(url_for("play"))
        elif int(request.form.get("questionindex")) > 8 and int(request.form.get("questionindex")) >= 1:
            dialogue = game["case"]["dialogue"][request.form.get("suspect")][
                int(request.form.get("questionindex"))
            ]


        if not game["notebook"]:
            game["notebook"].append(
                {
                    "name": request.form.get("suspect"),
                    "question": dialogue["q"],
                    "answer": dialogue["a"],
                    "pinned": False,
                }
            )
            game["questions_left"] -= 1

            return redirect(request.referrer or url_for("play"))
        else:
            for entry in game["notebook"]:
                if (
                    entry["name"] == request.form.get("suspect")
                    and entry["question"] == dialogue["q"]
                ):
                    already_made = True
                    session["is_made"] = True
                    return redirect(request.referrer or url_for("play"))
                else:
                    session["is_made"] = False
                    already_made = False

            if not already_made:
                game["notebook"].append(
                    {
                        "name": request.form.get("suspect"),
                        "question": dialogue["q"],
                        "answer": dialogue["a"],
                        "pinned": False,
                    }
                )
                game["questions_left"] -= 1

                return redirect(request.referrer or url_for("play"))
            return redirect(request.referrer or url_for("play"))


@app.route("/pin", methods=["POST"])
def pin():
    gameid = session.get("gameid")
    game = GAMES.get(gameid)

    if game is None:
        return redirect(url_for("start"))

    entry_index = int(request.form.get("entry-index"))

    if entry_index is None or entry_index > 12 or entry_index < 0 or entry_index >= len(game["notebook"]):
        return redirect(url_for("play"))

    game["notebook"][entry_index]["pinned"] = not game["notebook"][entry_index][
        "pinned"
    ]
    params = {"suspect": request.form.get("suspect"), "scroll": "bottom"}

    return redirect(url_for("play", **params))


@app.route("/addnote", methods=["POST"])
def addnote():
    gameid = session.get("gameid")
    game = GAMES.get(gameid)

    if game is None:
        return redirect(url_for("start"))

    noteindex = int(request.form.get("pinnednotesi"))

    if noteindex > 12 or noteindex is None:
        return redirect(url_for("play"))

    note = request.form.get("notefornote")
    game["notebook"][noteindex]["note"] = note

    if len(note) > 50:
        note = note[:50]

    params = {"suspect": request.form.get("suspect"), "scroll": "bottom"}

    return redirect(url_for("play", **params))


@app.route("/accuse", methods=["GET"])
def accuse_get():
    gameid = session.get("gameid")
    game = GAMES.get(gameid)
    if game is None:
        return redirect(url_for("start"))
    return render_template("accuse.html", suspects=suspects)


@app.route("/accuse", methods=["POST"])
def accuse_post():
    gameid = session.get("gameid")
    game = GAMES.get(gameid)

    if game is None:
        return redirect(url_for("start"))

    accused_name = request.form["liarsuspect"]
    evidence_name = request.form["witnessuspect"]

    if accused_name == evidence_name:
        return redirect(url_for("accuse"))

    params = {"accused": accused_name, "evidence": evidence_name}



    if (
        accused_name == game["case"]["liar"]
        and evidence_name == game["case"]["witness"]
    ):
        game["won"] = True
        return redirect(url_for("reveal", **params))
    else:
        game["won"] = False
        return redirect(url_for("reveal", **params))


@app.route("/reveal")
def reveal():
    gameid = session.get("gameid")
    game = GAMES.get(gameid)

    if game is None:
        return redirect(url_for("start"))

    game_won = game["won"]


    return render_template(
        "reveal.html",
        accused_suspect=request.args.get("accused"),
        witness=request.args.get("evidence"),
    )


if __name__ == "__main__":
    app.run()
