"""
Programma izveidota: 22.10.2026

Programma izveido darbību servera klasi, kas, saņemot tekstu, veic teksta burtošanas funkciju.
Šis ir izmēģinājums lai saprastu kā tiks nosūtīts teksts (arī "izvads uz ekrāna") un kā tiks pārtraukta teksta izvade

Pēdējās izmaiņas: 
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
        rospy.loginfo("darbības serveris tiek sāknēts")

    def izpildit(self, goal):
        for i.letter in enumerate(goal.text.lower())
        if self.is_preempt_requested():
            self.beigt_kustibu()
            self.action_server.set_preempted()
            return

        self.t.burtot(letter) #varētu izveidot/pārveidot burtošanas metodi par burtu atveidošanas metodi. 1 kopīga metode, lai nav 100 rindiņu loģika.
        self.action_server.publish_feedback(BurtotFeedback(izvada_burtu=letter))
        
        rate = rospy.Rate(50)
        while not self.pabeigts():
            if self.action_server.is_preempt_requested():
                self.beigt_kustibu()
                self.action_server.set_preempted()
                return
            rate.sleep()

        self.action_server.set_succeeded(BurtotResult(ok=True))

def beigt_kustibu() #TODO pārtraukt kustību kkā
def pabeigts() #TODO dod ziņu, ka kustība ir pabeigta
