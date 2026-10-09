'''
24.08.2026
Programma izvada uz ekrāna (un rokas 02.09.2026) pareizu laiku un iegūst laika prognozes api statusa kodu
TODO: dabūt, ka izvada laika prognozes datus. "Sobrīd vnk nestrādā api atslēga or smth
Autors: Katrīna Anna Graudiņa
'''
import requests
from datetime import datetime, timedelta
import pytz
from kustibas.zimes import Tveriens
import rospy

#kkā jāizņem
API_KEY = "c32973165b481c42191e1f316809af50"

tagad = datetime.now()
t = Tveriens()

pilseta = "Riga"

virziens = { 0 :"Z", 1 : "ZA", 2 : "A", 3 : "DA", 4 : "D", 5 : "DR", 6 : "R", 7 : "ZR"}

def veja_virziens(dati):
    for key, value in virziens.items():
        if int(dati/45) == key: # /45, jo vēja virziens tiek mērtīts grādos
            return value

#šī brīža laika prognoze
def laiks_tagad(t):
    weather_data = requests.get(
        f"https://api.openweathermap.org/data/2.5/weather?q={pilseta}&appid={API_KEY}&units=metric&lang=la") #prasījuma izsaukums

    #Pārveido laiku uz Rīgas laiku (laika zonas 'n stuff)
    laikaz = pytz.timezone('Europe/Riga')
    rigal = tagad.astimezone(laikaz)
    laiks = rigal.strftime("%H:%M:%S")
    print("Pareizs laiks: ", laiks)

    #print(weather_data.status_code) #vnk pārbaudīt kāds ir savienojuma statuss

    if weather_data.status_code == 200: #nozīmē, ka ir kontakts
        #print(weather_data.json()) #izdrukā visus datus kā ir json failā
        apstakli = weather_data.json()['weather'][0]['description']
        temperatura = weather_data.json()['main']['temp']
        jutas = weather_data.json()['main']['feels_like']
        vejs = weather_data.json()['wind']['speed']
        veja_virz = veja_virziens(int(weather_data.json()['wind']['deg']))

        print(apstakli)
        #t.run(apstakli)
        print("temperatūra:",int(temperatura), "C")
        print("pēc sajūtām:",int(jutas), "C")
        print("vējš:", vejs, "m/s", veja_virz)

        if 'rain' in weather_data.json():
            lietus = weather_data.json()['rain']['1h']
            print("lietus daudzums:", lietus, "mm/h")
        elif 'snow' in weather_data.json():
            sniegs = weather_data.json()['snow']['1h']
            print("sniega daudzums:", sniegs, "mm/h")
        #t.run("šībrīža laikapstākļi")
        rospy.sleep(0.5)
        #t.run(apstakli)

#laika prognoze šai dienai un nākamajai dienai
def prognoze(t, x):
    forecast_data = requests.get(
        f"https://api.openweathermap.org/data/2.5/forecast?q={pilseta}&appid={API_KEY}&units=metric&lang=la") #prasījuma izsaukums
    #print(forecast_data.json())
    kad = None
    progn = ""
    #šodienas laika prognoze
    if x == '2':
        kad = tagad.date()
    #rītdienas laika prognoze
    elif x == '3':
        kad = (tagad + timedelta(days=1)).date()
    else:
        print("Nezinu tādu")
        return

    for dati in forecast_data.json()['list']:
        datu_laiks = datetime.fromtimestamp(dati['dt'])
        if datu_laiks.date() == kad and datu_laiks.hour == 15:
            progn = dati['weather'][0]['description']
            temperatura = dati['main']['temp']
            jutas = dati['main']['feels_like']
            vejs = dati['wind']['speed']
            veja_virz = veja_virziens(int(dati['wind']['deg']))

    print(progn)
    #t.run(progn)
    print("temperatūra:",temperatura, "C")
    print("pēc sajūtām:",jutas, "C")
    print("vējš:", vejs, "m/s", veja_virz)
    
if __name__ == "__main__":
    t = Tveriens()
    ko = input("1 - šobrīd, 2 - šodien, 3 - rīt ")
    if ko == '1':
        laiks_tagad(t)
    else:
        prognoze(t, ko)
