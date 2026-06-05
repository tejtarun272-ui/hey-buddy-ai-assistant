import speech_recognition as sr
import os
from weather import get_weather
from distance import get_distance

# ----------------------------
# Speak Function
# ----------------------------

def speak(text):
    print("Hey Buddy:", text)
    os.system(f'say "{text}"')

# ----------------------------
# Listen Function
# ----------------------------

def listen():

    r = sr.Recognizer()

    try:

        with sr.Microphone() as source:

            print("Listening...")

            r.adjust_for_ambient_noise(source, duration=1)

            audio = r.listen(
                source,
                timeout=30,
                phrase_time_limit=15
            )

        text = r.recognize_google(audio)

        print("You:", text)

        return text

    except Exception as e:

        print("ERROR TYPE:", type(e).__name__)
        print("ERROR MESSAGE:", repr(e))

        return ""

# ----------------------------
# Wake Word
# ----------------------------

speak("Say Hey Buddy to start.")

while True:

    command = listen().lower()

    if "hey buddy" in command:

        speak(
            "Hi Tarun. I am Hey Buddy. How can I help you?"
        )

        break

# ----------------------------
# Ride Request
# ----------------------------

command = ""

while command == "":
    command = listen()

if "ride" in command.lower():

    # ----------------------------
    # Source Location
    # ----------------------------

    speak("Where are you now?")

    source_location = ""

    while source_location == "":
        source_location = listen()

    # ----------------------------
    # Destination
    # ----------------------------

    speak("Where do you want to go?")

    destination = ""

    while destination == "":
        destination = listen()

    # ----------------------------
    # Passenger Count
    # ----------------------------

    speak(
        f"I heard {destination}. "
        f"How many passengers are travelling?"
    )

    passenger_text = ""

    while passenger_text == "":

        passenger_text = listen()

        if passenger_text == "":

            speak(
                "I did not hear you. Please tell me the number of passengers."
            )

    passenger_text = passenger_text.lower()

    passengers = 1

    if (
        "three" in passenger_text
        or "3" in passenger_text
    ):
        passengers = 3

    elif (
        "two" in passenger_text
        or "2" in passenger_text
    ):
        passengers = 2

    elif (
        "four" in passenger_text
        or "4" in passenger_text
    ):
        passengers = 4

    # ----------------------------
    # Real Data
    # ----------------------------

    weather = get_weather()

    distance = get_distance(
        source_location + " Bengaluru",
        destination + " Bengaluru"
    )

    print("Distance:", distance, "KM")

    # ----------------------------
    # Smart Recommendation
    # ----------------------------

    if weather.lower() == "rain":

        ride = "Cab"
        fare = round(80 + (distance * 15))

    elif passengers >= 4:

        ride = "Cab"
        fare = round(80 + (distance * 15))

    elif passengers >= 2:

        ride = "Auto"
        fare = round(40 + (distance * 12))

    elif distance < 3:

        ride = "Bike"
        fare = round(30 + (distance * 10))

    elif distance < 10:

        ride = "Auto"
        fare = round(40 + (distance * 12))

    else:

        ride = "Cab"
        fare = round(80 + (distance * 15))

    # ----------------------------
    # Recommendation Output
    # ----------------------------

    speak(
        f"Current weather is {weather}. "
        f"Distance is {distance} kilometers. "
        f"{passengers} passengers are travelling. "
        f"I recommend a {ride}. "
        f"Estimated fare is {fare} rupees. "
        f"Would you like to confirm this ride?"
    )

    # ----------------------------
    # Confirmation
    # ----------------------------

    confirmation = ""

    while confirmation == "":

        confirmation = listen()

        if confirmation == "":

            speak("Please say yes or no.")

    if "yes" in confirmation.lower():

        speak(
            "Great. Your ride is confirmed. Have a safe journey."
        )

    else:

        speak(
            "Okay. Ride cancelled."
        )

else:

    speak(
        "Sorry. I can only help with ride booking right now."
    )