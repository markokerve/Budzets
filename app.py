from csv import DictReader, DictWriter
from datetime import datetime
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

DATU_FAILS = Path("dati.csv")
dati = []


def ieladet_datus():
    dati.clear()

    if not DATU_FAILS.exists() or DATU_FAILS.stat().st_size == 0:
        return

    with DATU_FAILS.open("r", newline="", encoding="utf-8") as csv_fails:
        lasitajs = DictReader(csv_fails)
        for rinda in lasitajs:
            try:
                dati.append(
                    {
                        "tips": rinda["tips"],
                        "summa": float(rinda["summa"]),
                        "apraksts": rinda["apraksts"],
                        "datums": rinda["datums"],
                    }
                )
            except (KeyError, TypeError, ValueError):
                continue


def saglabat_datus():
    with DATU_FAILS.open("w", newline="", encoding="utf-8") as csv_fails:
        lauki = ["tips", "summa", "apraksts", "datums"]
        rakstitajs = DictWriter(csv_fails, fieldnames=lauki)
        rakstitajs.writeheader()
        rakstitajs.writerows(dati)


def kopsavilkums(ieraksti):
    ienakumi = sum(ier["summa"] for ier in ieraksti if ier["tips"] == "Ienākums")
    izdevumi = sum(ier["summa"] for ier in ieraksti if ier["tips"] == "Izdevums")
    return {
        "ienakumi": ienakumi,
        "izdevumi": izdevumi,
        "bilance": ienakumi - izdevumi,
    }


@app.route("/")
def index():
    filtrs = request.args.get("tips", "Visi")
    datuma_filtrs = request.args.get("datums", "").strip()

    atlasitie = list(enumerate(dati))
    if filtrs in {"Ienākums", "Izdevums"}:
        atlasitie = [(indekss, ier) for indekss, ier in atlasitie if ier["tips"] == filtrs]

    if datuma_filtrs:
        atlasitie = [(indekss, ier) for indekss, ier in atlasitie if ier["datums"] == datuma_filtrs]

    return render_template(
        "index.html",
        dati=atlasitie,
        kopsavilkums=kopsavilkums(dati),
        aktivais_filtrs=filtrs,
        aktivais_datums=datuma_filtrs,
        sodien=datetime.today().strftime("%Y-%m-%d"),
        kluda=request.args.get("kluda", ""),
    )


@app.route("/pievienot", methods=["POST"])
def pievienot():
    tips = request.form.get("tips", "").strip()
    summa_teksts = request.form.get("summa", "").strip().replace(",", ".")
    apraksts = request.form.get("apraksts", "").strip()
    datums = request.form.get("datums", "").strip()

    if tips not in {"Ienākums", "Izdevums"}:
        return redirect(url_for("index", kluda="Izvēlies derīgu ieraksta tipu."))

    if not apraksts:
        return redirect(url_for("index", kluda="Apraksts nedrīkst būt tukšs."))

    if not datums:
        datums = datetime.today().strftime("%Y-%m-%d")

    try:
        datetime.strptime(datums, "%Y-%m-%d")
    except ValueError:
        return redirect(url_for("index", kluda="Datums nav pareizā formātā."))

    try:
        summa = float(summa_teksts)
    except ValueError:
        return redirect(url_for("index", kluda="Summai jābūt skaitlim."))

    if summa <= 0:
        return redirect(url_for("index", kluda="Summai jābūt lielākai par 0."))

    dati.append(
        {
            "tips": tips,
            "summa": summa,
            "apraksts": apraksts,
            "datums": datums,
        }
    )
    saglabat_datus()
    return redirect(url_for("index"))


@app.route("/dzest/<int:ieraksta_id>", methods=["POST"])
def dzest(ieraksta_id):
    if 0 <= ieraksta_id < len(dati):
        dati.pop(ieraksta_id)
        saglabat_datus()
    return redirect(url_for("index"))


@app.route("/bilance")
def bilance_lapa():
    return render_template("bilance.html", kopsavilkums=kopsavilkums(dati), dati=dati)


ieladet_datus()


if __name__ == "__main__":
    app.run(debug=True)
