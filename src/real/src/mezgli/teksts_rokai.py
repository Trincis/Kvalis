#!/usr/bin/env python3
"""
Programma izveidota: 19.10.2026
Programma veic abonenta lomu tēmai "teksts_rokai".
Programmas mērķis ir nodrošināt teksta saņemšanu robota kontroles modulī

TODO:
    Jāizveido izdevējs, kas padod informāciju tēmai "teksts_rokai"
    pārveidot šo tā, ka tiešām izsauc darīšanu pa burtam? I guess burtosana() tad būs lieka...
    Izprast kā šis vispār jāraksta un jāiesaista projektā!!!

Autors: Katrīna Anna Graudiņa
"""
import rospy
import threading, queue
from std_msgs.msg import String

rospy.init_node("teksts_rokai")

uzd = queue.Queue()
partraukt = threading.Event()

def iztuksot_rindu():
    while not uzd.empty():
        try:
            uzd.get_nowait()
        except queue.Empty:
            break

def pie_teksta(msg):
    iztuksot_rindu()
    partraukt.set()
    uzd.put(msg.data)

def stop(_msg):
    iztuksot_rindu()
    partraukt_set()

def burtot(teksts):
    for ch in teksts.lower():
        if partraukt.set():
            break

