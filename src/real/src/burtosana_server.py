#!/usr/bin/env python3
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
import pazinojumi.zinojumi as zino

from real.msg import BurtotFeedback, BurtotResult, BurtotAction

class burtoServeris():
    def __init__(self):
        self._burto = Tveriens()
        self._feedback = BurtotFeedback()
        self._result = BurtotResult()
        self._server = actionlib.SimpleActionServer('burtojam', BurtotAction, execute_cb=self.izpildit, auto_start=False)
        self._server.start()

        rospy.loginfo("darbības serveris tiek palaists")

    def izpildit(self, goal):

        teksts = goal.teksts
        rospy.loginfo("burtos: "+teksts) #izvada termināli, ko burtos

        try:
            for i, burts in enumerate(teksts.lower()):
                #ja grib apturēt burtošanu pirms tā ir pabeigta
                print("burtoju mierīgi")
                print(self._server.is_preempt_requested())
                if self._server.is_preempt_requested() or rospy.is_shutdown():
                    print("pārtrauca...")
                    return self.beigt_kustibu()

                self._feedback.izvada_burtu = i
                self._server.publish_feedback(self._feedback)

                self._burto.burtot(burts) #pa burtam burtošana. TODO jāuztaisa Tveriens klases metode šim
        
            if self._server.is_preempt_requested() or rospy.is_shutdown():
                return self.beigt_kustibu()

            self._result.pabeigts = True
            self._server.set_succeeded(self._result)
        except (zino.KustibaKluda, zino.SatursKluda) as e:
            rospy.logerr(f"Burtošana neizdevās: {e}")
            self._result.pabeigts = False
            self._server.set_aborted(self._result, str(e))


    def beigt_kustibu(self): #TODO pārtraukt kustību kkā
        self._result.pabeigts = False
        self._server.set_preempted(self._result, "burtošana pārtraukta")
        
if __name__ == '__main__':
    rospy.init_node('burtot')
    try:
        server = burtoServeris()
    except (zino.KustibaKluda, zino.SatursKluda) as e:
        rospy.logerr(f"Burtošanas serveri neizdevās palaist: {e}")
    rospy.spin()
