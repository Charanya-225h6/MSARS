import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__)))
from models.RunSVM import getDept
from models.RunSVM import getDept
from models.sentiment import Get_Senti
from ocr.get_text import GetText
def process_news(news_input, image_file=None):
    if image_file:
        news_input = GetText(image_file)
        print(f"Extracted Text from Image: {news_input}")
    dept = getDept(news_input)
    print(f"Predicted Department: {dept}")
    sentiment = Get_Senti(news_input)
    print(f"Sentiment: {sentiment}")
news = "Government has taken various policy decisions and initiatives to increase the share of Indian seafarers at the global level: Shri Mansukh Mandaviya."
process_news(news)
image_path = "path_to_image.jpg"  
process_news(news,image_file=image_path)