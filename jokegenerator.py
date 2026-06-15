import requests #importing the requests library to make HTTP requests

r_joke=requests.get("https://official-joke-api.appspot.com/random_joke") #API for random jokes  

joke=r_joke.json() #converting the response to json format 

print(joke["setup"]) 
print(joke["punchline"])