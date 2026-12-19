import speech_to_text
import text_to_speech
import datetime
import webbrowser
import weather
def Action(data):
    user_data = data.lower()

    if "what is your name" in user_data:
        text_to_speech.text_to_speech("My name is virtual assitent to help you in to dealing life")
        return "My name is virtual assitent"

    elif "hello" in user_data or "hye" in user_data:
         text_to_speech.text_to_speech("hi sir how i can help you day")
         return "hi sir how i can help you day"

    elif "good morning" in  user_data:
         text_to_speech.text_to_speech(" good morning sir")
         return " good morning sir"
    elif "time now" in user_data:
        current_time =datetime.datetime.now()
        Time = (str)(current_time) + "Hour", (str)(current_time.minute) + "Minute"
        speech_to_text.speech_to_text(Time)
        return Time


    elif "shutdown" in user_data:
        text_to_speech.text_to_speech("ok sir")
        return "ok sir"

    elif "play music" in user_data:
        webbrowser.open("htts://gaama.com/")
        text_to_speech.text_to_speech(" gaana.com is now ready for you")
        return " gaana.com is now ready for you"

    elif "open youtuble" in user_data:
        webbrowser.open("https://www.youtube.com/watch?v=xmwI6VB_wUM")
        text_to_speech.text_to_speech(" youtuble.com is now ready for you")
        return " youtuble.com is now ready for you"
    elif "open google" in user_data:
        webbrowser.open("htts://google.com/")
        text_to_speech.text_to_speech(" google.com is now ready for you")
        return " google.com is now ready for you"

    elif "open facebook" in user_data:
         webbrowser.open("htts://facebook.com/")
         text_to_speech.text_to_speech(" facebook.com is now ready for you")
         return " facebook.com is now ready for you"

    elif "weather" in user_data:
        ans = weather.weather()
        text_to_speech.text_to_speech(ans)
        return ans

    else:
        text_to_speech.text_to_speech(" i am not able to understand what you say")
        return " i am not able to understand what you say"





