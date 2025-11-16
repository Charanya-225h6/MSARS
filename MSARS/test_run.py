from Models.RunSVM import getDept

news = "The agriculture budget has increased this year."
department = getDept(news)
print("Predicted Department:", department)
