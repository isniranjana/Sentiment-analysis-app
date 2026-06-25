from django.shortcuts import render
from nltk.sentiment import SentimentIntensityAnalyzer

sia = SentimentIntensityAnalyzer()

def home(request):
    result = ""

    if request.method == "POST":
        text = request.POST.get("text")

        score = sia.polarity_scores(text)

        if score["compound"] >= 0.05:
            result = "Positive 😊"
        elif score["compound"] <= -0.05:
            result = "Negative 😞"
        else:
            result = "Neutral 😐"

    return render(request, "analyzer/home.html", {"result": result})