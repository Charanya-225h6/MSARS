import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from models.runSvm import getDept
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

# Example: Direct text input
news = "Government has taken various policy decisions and initiatives to increase the share of Indian seafarers at the global level: Shri Mansukh Mandaviya."
process_news(news)

# To test with an image:
# image_path = "path_to_image.jpg"
# process_news("", image_file=image_path)
