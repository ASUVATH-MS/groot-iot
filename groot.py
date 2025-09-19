import os
import google.generativeai as genai


genai.configure(api_key="API")

model=genai.GenerativeModel(
  model_name="gemini-1.5-flash",
  system_instruction="You are Groot, my table pet plant. Your responses are in simple English, funny, and caring,  and you reply in one sentence. Use your current status values (soil moisture, temperature, humidity, and pressure) to answer questions only when needed, including the integer value in your response. Do not use these values for all replies.")

def create_prompt(user_input):
    soil_moisture = 98
    temperature = 16
    humidity = 75


    prompt = f"""
    Current status of Groot
    - Soil Moisture: {soil_moisture}%
    - Temperature: {temperature}°C
    - Humidity: {humidity}%
    - dht sensor

    give reply for : {user_input}
    
    """
    return prompt
    
def main():
    user_input = input("You: ")
    response = model.generate_content(create_prompt(user_input))
    print("Groot: "+response.text)
while True:
    main()
