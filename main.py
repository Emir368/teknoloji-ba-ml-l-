from flask import Flask, render_template
import random
app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template("index.html")
@app.route("/bilgiler")
def bilgi():
    bilgiler=["Teknolojik ilişkiler çalışması, modern matematiksel programlamayla ilgili alanlardan biridir.", "Sosyal ağların olumlu ve olumsuz yanları vardır ve bu platformların kullanımında her şeyin farkında olmalıyız", "Teknolojik etkileşimle mücadele eden bireylerin bir yolu, zevk veren ve ruh halini iyileştirici faaliyet göstermektir."]
    return '<p>' + random.choice(bilgiler) + '<p>'

app.run(debug=True)