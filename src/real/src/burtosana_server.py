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

from real.msg import BurtotFeedback, BurtotResult, BurtotAction

class burtoServeris():
    def __init__(self):
        self._burto = Tveriens()
        self._feedback = BurtotFeedback()
        self._result = BurtotResult()
        self._server = actionlib.SimpleActionServer('burtojam', BurtotAction, execute_cb=self.izpildit, auto_start=False)
        self._server.start()

        rospy.loginfo("darbības serveris tiek sāknēts")

    def izpildit(self, goal):

        teksts = goal.teksts
        rospy.loginfo("burtos: "+teksts) #izvada termināli, ko burtos

        for i, burts in enumerate(teksts.lower()):
            #ja grib apturēt burtošanu pirms tā ir pabeigta
            if self._server.is_preempt_requested() or rospy.is_shutdown():#pieprasa priekšlaicīgu pārtraukšanu
                self.beigt_kustibu() #pārtrauc
                self._result.pabeigts = False
                self._server.set_preempted(self._result, "burtošana pārtraukta") #dod atzīmi "pārtraukts"
                return

            self._feedback.izvada_burtu = i
            self._server.publish_feedback(self._feedback)

            self._burto.burtot(burts) #pa burtam burtošana. TODO jāuztaisa Tveriens klases metode šim
        
        if self._server.is_preempt_requested(): #vai prasa pārtraukt?
            self.beigt_kustibu()
            self._result.pabeigts = False
            self._server.set_preempted(self._result, "burtošana pārtraukta")
            return
            rospy.sleep()

        self._result.pabeigts = True
        self._server.set_succeeded(self._result)

    def beigt_kustibu(self): #TODO pārtraukt kustību kkā
        self._burto.hand_commander.send_stop_trajectory_unsafe()

if __name__ == '__main__':
    rospy.init_node('burtot')
    server = burtoServeris()
    rospy.spin()
