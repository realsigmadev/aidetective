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

    return redirect(url_for("play"))


@app.route("/play")
def play():
    gameid = session.get("gameid")
    game = GAMES.get(gameid)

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

    if game["questions_left"] <= 0:
        return redirect(url_for("play"))
    else:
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

            if already_made == False:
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

    entry_index = int(request.form.get("entry-index"))

    game["notebook"][entry_index]["pinned"] = not game["notebook"][entry_index][
        "pinned"
    ]
    params = {"suspect": request.form.get("suspect")}
    params["scroll"] = "bottom"

    return redirect(url_for("play", **params))


@app.route("/addnote", methods=["POST"])
def addnote():
    gameid = session.get("gameid")
    game = GAMES.get(gameid)

    noteindex = int(request.form.get("pinnednotesi"))
    note = request.form.get("notefornote")
    game["notebook"][noteindex]["note"] = note

    params = {"suspect": request.form.get("suspect")}
    params["scroll"] = "bottom"

    return redirect(url_for("play", **params))


@app.route("/accuse", methods=["GET"])
def accuse_get():
    return render_template("accuse.html", suspects=suspects)


@app.route("/accuse", methods=["POST"])
def accuse_post():
    gameid = session.get("gameid")
    game = GAMES.get(gameid)

    accused_name = request.form["liarsuspect"]
    evidence_name = request.form["witnessuspect"]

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
    game_won = game["won"]

    return render_template(
        "reveal.html",
        accused_suspect=request.args.get("accused"),
        witness=request.args.get("evidence"),
    )


if __name__ == "__main__":
    app.run()
