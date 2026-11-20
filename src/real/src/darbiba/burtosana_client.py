#!/usr/bin/env python3
"""
Programma izveidota: 02.11.2026 ? -jāpārbauda github

Programma nodrošina ros darbību klienta (Ros action client) darbību.

Jaunākās izmaiņas: 20.11.2026 - gaida līdz sasniegts iepriekšējais mērķis

Autors: Katrīna Anna Graudiņa, kg21076
"""
import rospy
import actionlib
from std_msgs.msg import String
from real.msg import BurtotAction, BurtotGoal

def main(teksts):
    rospy.init_node("burtot_klients")
    klients = actionlib.SimpleActionClient("burtojam", BurtotAction)#sāknē Ros darbības klientu
    klients.wait_for_server()

    def pabeigts(status, result):
        rospy.loginfo("statuss: %s, pabeigts: %s", status, result.pabeigts)

    def sanem(msg):
        rospy.loginfo("Saņemts: "+msg.data)#saņemtais teksts
        klients.send_goal(BurtotGoal(teksts=msg.data), done_cb=pabeigts)#padod saņemto tekstu kā mērķi. Padota tiek arī f-cija pabeigts(), lai ar tās palīdzību izvadītu izpildes beigu informāciju
        #klients.wait_for_result()
    
    rospy.Subscriber('/burtot/teksts', String, sanem)#sāk sekot Ros tēmai '/burtot/teksts', kas komunicē ar simbolu virknes tipa mainīgo. Saņemtos datus apstrādā ar f-ciju sanem()
    rospy.spin()
    #merkis = BurtotGoal(teksts=teksts)

    #klients.send_goal(merkis)
    #rospy.sleep(2.5)
    #klients.cancel_goal()
    #klients.wait_for_result()#rospy.Duration.from_sec(5.0))
    #rospy.loginfo("statuss: %s, pabeigts: %s", klients.get_goal_status_text(), klients.get_result().pabeigts)
    return


if __name__ == "__main__":
    main("Sveiks! Te roka")
