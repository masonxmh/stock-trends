
########### Flask Application ##################
# Dependencies and Setup
import numpy as np
import sqlalchemy
from sqlalchemy.ext.automap import automap_base
from sqlalchemy.orm import Session
from sqlalchemy import create_engine, func
from collections import defaultdict
from flask import Flask, jsonify, render_template
# from flask_sqlalchemy import SQLAlchemy
import pandas as pd

# Flask Setup
#################################################
app = Flask(__name__)
#app.config['JSON_SORT_KEYS'] = False 

#################################################
# Database Setup
#################################################
##app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
#app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///Final_Sentiment_Analysis_Stock_Tweets.sqlite"
# db = SQLAlchemy(app)

engine = create_engine("sqlite:///Final_Sentiment_Analysis_Stock_Tweets.sqlite")

# # reflect an existing database into a new model
Base = automap_base()
# # reflect the tables
Base.prepare(engine, reflect=True)

aapl = Base.classes.AAPL
amd = Base.classes.AMD
amzn = Base.classes.AMZN
baba = Base.classes.BABA
fb = Base.classes.FB
msft = Base.classes.MSFT
nflx = Base.classes.NFLX
nvda = Base.classes.NVDA
tsla = Base.classes.TSLA
twtr = Base.classes.TWTR


#################################################
# Flask Routes
#################################################
@app.route("/")
def home():
    """Return the homepage."""
    return render_template("index.html")
# @app.route("/appl.html")
# def f_appl():
#     """Return the homepage."""
#     return render_template("index.html")
# @app.route("/amzn.html")
# def f_amzn():
#     """Return the homepage."""
#     return render_template("index.html")



@app.route("/data")
def sentiment():
    """Return the Sentiment Analysis Results"""
    return render_template("table.html")







@app.route("/api/aapl")
def apple():
    session = Session(engine)
    sel = []
    sel = [
        
        aapl.index,
        aapl.author_id,
        aapl.created_at,
        aapl.like_count,
        aapl.quote_count,
        aapl.reply_count,
        aapl.retweet_count,
        aapl.text,
        aapl.sentiment_Result,
        aapl.sentiment_Percent_negative,
        aapl.sentiment_Percent_positive,
        aapl.text_length

    ]

    results = session.query(*sel).order_by(aapl.index.desc()).all()

    cur = []

    for i in results:
        json_aapl = {}

        json_aapl["index"] = i[0]
        json_aapl["author_id"] = i[1]
        json_aapl["created_at"] = i[2]
        json_aapl["like_count"] = i[3]
        json_aapl["quote_count"] = i[4]
        json_aapl["reply_count"] = i[5]
        json_aapl["retweet_count"] = i[6]
        json_aapl["text"] = i[7]
        json_aapl["sentiment_Result"] = i[8]
        json_aapl["sentiment_Result_negative"] = i[9]
        json_aapl["sentiment_Result_positive"] = i[10]
        json_aapl["text_length"] = i[11]

        cur.append(json_aapl)

    session.close()
        
    return jsonify(list(cur))

@app.route("/api/amd")
def amd_f():
    session = Session(engine)
    sel = []
    sel = [
        
        amd.index,
        amd.author_id,
        amd.created_at,
        amd.like_count,
        amd.quote_count,
        amd.reply_count,
        amd.retweet_count,
        amd.text,
        amd.sentiment_Result,
        amd.sentiment_Percent_negative,
        amd.sentiment_Percent_positive,
        amd.text_length

    ]

    results = session.query(*sel).order_by(amd.index.desc()).all()

    cur = []

    for i in results:
        json_amd = {}

        json_amd["index"] = i[0]
        json_amd["author_id"] = i[1]
        json_amd["created_at"] = i[2]
        json_amd["like_count"] = i[3]
        json_amd["quote_count"] = i[4]
        json_amd["reply_count"] = i[5]
        json_amd["retweet_count"] = i[6]
        json_amd["text"] = i[7]
        json_amd["sentiment_Result"] = i[8]
        json_amd["sentiment_Result_negative"] = i[9]
        json_amd["sentiment_Result_positive"] = i[10]
        json_amd["text_length"] = i[11]

        cur.append(json_amd)

    session.close()
        
    return jsonify(list(cur))

@app.route("/api/amzn")
def amzn_f():
    session = Session(engine)
    sel=[]
    sel = [
        
        amzn.index,
        amzn.author_id,
        amzn.created_at,
        amzn.like_count,
        amzn.quote_count,
        amzn.reply_count,
        amzn.retweet_count,
        amzn.text,
        amzn.sentiment_Result,
        amzn.sentiment_Percent_negative,
        amzn.sentiment_Percent_positive,
        amzn.text_length

    ]

    results = session.query(*sel).order_by(amzn.index.desc()).all()

    cur = []

    for i in results:
        json_amzn = {}

        json_amzn["index"] = i[0]
        json_amzn["author_id"] = i[1]
        json_amzn["created_at"] = i[2]
        json_amzn["like_count"] = i[3]
        json_amzn["quote_count"] = i[4]
        json_amzn["reply_count"] = i[5]
        json_amzn["retweet_count"] = i[6]
        json_amzn["text"] = i[7]
        json_amzn["sentiment_Result"] = i[8]
        json_amzn["sentiment_Result_negative"] = i[9]
        json_amzn["sentiment_Result_positive"] = i[10]
        json_amzn["text_length"] = i[11]

        cur.append(json_amzn)

    session.close()
        
    return jsonify(list(cur))

# Alibaba
@app.route("/api/baba")
def baba_f():
    session = Session(engine)
    sel=[]
    sel = [
        
        baba.index,
        baba.author_id,
        baba.created_at,
        baba.like_count,
        baba.quote_count,
        baba.reply_count,
        baba.retweet_count,
        baba.text,
        baba.sentiment_Result,
        baba.sentiment_Percent_negative,
        baba.sentiment_Percent_positive,
        baba.text_length

    ]

    results = session.query(*sel).order_by(baba.index.desc()).all()

    cur = []

    for i in results:
        json_baba = {}

        json_baba["index"] = i[0]
        json_baba["author_id"] = i[1]
        json_baba["created_at"] = i[2]
        json_baba["like_count"] = i[3]
        json_baba["quote_count"] = i[4]
        json_baba["reply_count"] = i[5]
        json_baba["retweet_count"] = i[6]
        json_baba["text"] = i[7]
        json_baba["sentiment_Result"] = i[8]
        json_baba["sentiment_Result_negative"] = i[9]
        json_baba["sentiment_Result_positive"] = i[10]
        json_baba["text_length"] = i[11]

        cur.append(json_baba)

    session.close()
        
    return jsonify(list(cur))
# facebook
@app.route("/api/fb")
def face_f():
    session = Session(engine)
    sel=[]
    sel = [
        
        fb.index,
        fb.author_id,
        fb.created_at,
        fb.like_count,
        fb.quote_count,
        fb.reply_count,
        fb.retweet_count,
        fb.text,
        fb.sentiment_Result,
        fb.sentiment_Percent_negative,
        fb.sentiment_Percent_positive,
        fb.text_length

    ]

    results = session.query(*sel).order_by(fb.index.desc()).all()

    cur = []

    for i in results:
        json_fb = {}

        json_fb["index"] = i[0]
        json_fb["author_id"] = i[1]
        json_fb["created_at"] = i[2]
        json_fb["like_count"] = i[3]
        json_fb["quote_count"] = i[4]
        json_fb["reply_count"] = i[5]
        json_fb["retweet_count"] = i[6]
        json_fb["text"] = i[7]
        json_fb["sentiment_Result"] = i[8]
        json_fb["sentiment_Result_negative"] = i[9]
        json_fb["sentiment_Result_positive"] = i[10]
        json_fb["text_length"] = i[11]

        cur.append(json_fb)

    session.close()
        
    return jsonify(list(cur))
# Micriosoft
@app.route("/api/msft")
def msft_f():
    session = Session(engine)
    sel=[]
    sel = [
        
        msft.index,
        msft.author_id,
        msft.created_at,
        msft.like_count,
        msft.quote_count,
        msft.reply_count,
        msft.retweet_count,
        msft.text,
        msft.sentiment_Result,
        msft.sentiment_Percent_negative,
        msft.sentiment_Percent_positive,
        msft.text_length

    ]

    results = session.query(*sel).order_by(msft.index.desc()).all()

    cur = []

    for i in results:
        json_msft = {}

        json_msft["index"] = i[0]
        json_msft["author_id"] = i[1]
        json_msft["created_at"] = i[2]
        json_msft["like_count"] = i[3]
        json_msft["quote_count"] = i[4]
        json_msft["reply_count"] = i[5]
        json_msft["retweet_count"] = i[6]
        json_msft["text"] = i[7]
        json_msft["sentiment_Result"] = i[8]
        json_msft["sentiment_Result_negative"] = i[9]
        json_msft["sentiment_Result_positive"] = i[10]
        json_msft["text_length"] = i[11]

        cur.append(json_msft)

    session.close()
        
    return jsonify(list(cur))
# NFLX
@app.route("/api/nflx")
def nflx_f():
    session = Session(engine)
    sel=[]
    sel = [
        
        nflx.index,
        nflx.author_id,
        nflx.created_at,
        nflx.like_count,
        nflx.quote_count,
        nflx.reply_count,
        nflx.retweet_count,
        nflx.text,
        nflx.sentiment_Result,
        nflx.sentiment_Percent_negative,
        nflx.sentiment_Percent_positive,
        nflx.text_length

    ]

    results = session.query(*sel).order_by(nflx.index.desc()).all()

    cur = []

    for i in results:
        json_nflx = {}

        json_nflx["index"] = i[0]
        json_nflx["author_id"] = i[1]
        json_nflx["created_at"] = i[2]
        json_nflx["like_count"] = i[3]
        json_nflx["quote_count"] = i[4]
        json_nflx["reply_count"] = i[5]
        json_nflx["retweet_count"] = i[6]
        json_nflx["text"] = i[7]
        json_nflx["sentiment_Result"] = i[8]
        json_nflx["sentiment_Result_negative"] = i[9]
        json_nflx["sentiment_Result_positive"] = i[10]
        json_nflx["text_length"] = i[11]

        cur.append(json_nflx)

    session.close()
        
    return jsonify(list(cur))

# NVDIA
@app.route("/api/nvda")
def nvda_f():
    session = Session(engine)
    sel=[]
    sel = [
        
        nvda.index,
        nvda.author_id,
        nvda.created_at,
        nvda.like_count,
        nvda.quote_count,
        nvda.reply_count,
        nvda.retweet_count,
        nvda.text,
        nvda.sentiment_Result,
        nvda.sentiment_Percent_negative,
        nvda.sentiment_Percent_positive,
        nvda.text_length

    ]

    results = session.query(*sel).order_by(nvda.index.desc()).all()

    cur = []

    for i in results:
        json_nvda = {}

        json_nvda["index"] = i[0]
        json_nvda["author_id"] = i[1]
        json_nvda["created_at"] = i[2]
        json_nvda["like_count"] = i[3]
        json_nvda["quote_count"] = i[4]
        json_nvda["reply_count"] = i[5]
        json_nvda["retweet_count"] = i[6]
        json_nvda["text"] = i[7]
        json_nvda["sentiment_Result"] = i[8]
        json_nvda["sentiment_Result_negative"] = i[9]
        json_nvda["sentiment_Result_positive"] = i[10]
        json_nvda["text_length"] = i[11]

        cur.append(json_nvda)

    session.close()
        
    return jsonify(list(cur))
# Tesla
@app.route("/api/tsla")
def tsla_f():
    session = Session(engine)
    sel=[]
    sel = [
        
        tsla.index,
        tsla.author_id,
        tsla.created_at,
        tsla.like_count,
        tsla.quote_count,
        tsla.reply_count,
        tsla.retweet_count,
        tsla.text,
        tsla.sentiment_Result,
        tsla.sentiment_Percent_negative,
        tsla.sentiment_Percent_positive,
        tsla.text_length

    ]

    results = session.query(*sel).order_by(tsla.index.desc()).all()

    cur = []

    for i in results:
        json_tsla = {}

        json_tsla["index"] = i[0]
        json_tsla["author_id"] = i[1]
        json_tsla["created_at"] = i[2]
        json_tsla["like_count"] = i[3]
        json_tsla["quote_count"] = i[4]
        json_tsla["reply_count"] = i[5]
        json_tsla["retweet_count"] = i[6]
        json_tsla["text"] = i[7]
        json_tsla["sentiment_Result"] = i[8]
        json_tsla["sentiment_Result_negative"] = i[9]
        json_tsla["sentiment_Result_positive"] = i[10]
        json_tsla["text_length"] = i[11]

        cur.append(json_tsla)

    session.close()
        
    return jsonify(list(cur))
# Twitter
@app.route("/api/twtr")
def twtr_f():
    session = Session(engine)
    sel=[]
    sel = [
        
        twtr.index,
        twtr.author_id,
        twtr.created_at,
        twtr.like_count,
        twtr.quote_count,
        twtr.reply_count,
        twtr.retweet_count,
        twtr.text,
        twtr.sentiment_Result,
        twtr.sentiment_Percent_negative,
        twtr.sentiment_Percent_positive,
        twtr.text_length

    ]

    results = session.query(*sel).order_by(twtr.index.desc()).all()

    cur = []

    for i in results:
        json_twtr = {}

        json_twtr["index"] = i[0]
        json_twtr["author_id"] = i[1]
        json_twtr["created_at"] = i[2]
        json_twtr["like_count"] = i[3]
        json_twtr["quote_count"] = i[4]
        json_twtr["reply_count"] = i[5]
        json_twtr["retweet_count"] = i[6]
        json_twtr["text"] = i[7]
        json_twtr["sentiment_Result"] = i[8]
        json_twtr["sentiment_Result_negative"] = i[9]
        json_twtr["sentiment_Result_positive"] = i[10]
        json_twtr["text_length"] = i[11]

        cur.append(json_twtr)

    session.close()
        
    return jsonify(list(cur))


# @app.route("/api/aapl.html")
# def web():
#     return render_template("index.html")
# @app.route("/api/amd.html")
# def web():
#     return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)