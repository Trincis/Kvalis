"""
Programma izveidota: 22.10.2026

Programma izveido darbību servera klasi, kas, saņemot tekstu, veic teksta burtošanas funkciju.
Šis ir izmēģinājums lai saprastu kā tiks nosūtīts teksts (arī "izvads uz ekrāna") un kā tiks pārtraukta teksta izvade

Pēdējās izmaiņas: 27.10.2026 -  
Autors: Katrīna Anna Graudiņa, kg21076
"""
import rospy
import actionlib
from kustibas.daktilemmas import Tveriens

import real.msg

class burtoServeris():
    def __init__(self):
        self.action_server = actionlib.SimpleActionServer('burtojam', real.msg.BurtotAction, execute_cb=self.izpildit, auto_start=False)
        self.action_server.start()
        self.t = Tveriens()
        self.burtots = None #None - nav sākts, False - sākts, nav pabeigts, True - pabeigts
        rospy.loginfo("darbības serveris tiek sāknēts")

    def izpildit(self, goal):

        self.burtots = False

        for i.letter in enumerate(goal.text.lower())
        #ja grib apturēt burtošanu pirms tā ir pabeigta
        if self.is_preempt_requested():#pieprasa priekšlaicīgu pārtraukšanu
            self.beigt_kustibu() #pārtrauc
            self.action_server.set_preempted() #dod atzīmi "pārtraukts"
            return

        self.t.burtot(letter) #varētu izveidot/pārveidot burtošanas metodi par burtu atveidošanas metodi. 1 kopīga metode, lai nav 100 rindiņu loģika.
        self.action_server.publish_feedback(BurtotFeedback(izvada_burtu=letter))
        
        rate = rospy.Rate(50)
        while not self.pabeigts(): #nevis metodi bet vnk kādu bool tipa iekšējo mainīgo?
            if self.action_server.is_preempt_requested():
                self.beigt_kustibu()
                self.action_server.set_preempted()
                return
            rate.sleep()

        self.action_server.set_succeeded(BurtotResult(ok=True))

def beigt_kustibu(self): #TODO pārtraukt kustību kkā
    self.hand_commander.send_stop_trajectory_unsafe()

def pabeigts(self): #TODO dod ziņu, ka kustība ir pabeigta
    #pārbauda, ka teksts ir pabeigts? vai šim vajag atsevišķu metodi? - nedomāju
