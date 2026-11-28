import os
from dotenv import load_dotenv
load_dotenv()
username=os.getenv('APP_USERNAME')
password=os.getenv('APP_PASSWORD')
username1=os.getenv('APP_USERNAME')
password2=os.getenv('APP_PASSWORD')
url=os.getenv('BASE_URL')
print(username,password,url)