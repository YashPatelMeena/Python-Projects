from playsound import playsound
import time

def alarm(audio_file,time_interval):
    print(f"Alarm set for {time_interval} seconds from now...")
    time.sleep(time_interval)
    print("Time to wake up!")
    playsound(audio_file)

alarm(,10)