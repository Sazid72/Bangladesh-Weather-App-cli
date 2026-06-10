
import requests 
      
def weather_report(c):
   
    try:
      w_api_key = "YOUR_OPENWEATHER_API_KEY"
      response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={c},BD&units=metric&appid={w_api_key}")
      response.raise_for_status()
      content = response.json()


      temp = content['main']['temp']
      feels_like = content['main']['feels_like']
      humidity = content['main']['humidity']
      w_rep = content['weather'][0]
                      
      print(f"""
            Weather Report of {c} in Bangladesh:
            ====================================================================
            Description : {w_rep['description']}
            Temperature : {temp}°C
            Feels like  : {feels_like}°C
            Humidity    : {humidity}%
            ====================================================================== """)
      return True
    except requests.HTTPError as e:
         if e.response.status_code == 404:
              print("Please Enter a Valid City!")
              return False
         else:
              print(f'HTTP Error: {e.response.status_code}')
              return False
    except requests.RequestException:
      print("Network error. Please try again.")
    return False
          

    

