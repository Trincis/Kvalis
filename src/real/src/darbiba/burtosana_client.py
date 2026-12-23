#!/usr/bin/env python3
"""
Programma izveidota: 02.11.2026 ? -jāpārbauda github

Programma nodrošina ros darbību klienta (Ros action client) darbību.

Jaunākās izmaiņas: 20.11.2026 - gaida līdz sasniegts iepriekšējais mērķis

Autors: Katrīna Anna Graudiņa, kg21076
"""
import rospy
import actionlib
import queue
import threading #TODO: pārbaudīt vai strādā un visu nesabojā
import traceback
from std_msgs.msg import String, Empty
from real.msg import BurtotAction, BurtotGoal
from actionlib_msgs.msg import GoalStatus

def main(teksts):
    rospy.init_node("burtot_klients")
    klients = actionlib.SimpleActionClient("burtojam", BurtotAction)#palaiž ROS darbības klientu
    while not klients.wait_for_server(rospy.Duration(5)):
        if rospy.is_shutdown():
            return
        rospy.logwarn("Gaidam uz burtošanas serveri")

    #rinda = queue.Queue()
    #burto = threading.Event()
    def pabeigts():
        rospy.loginfo("statuss: %s, pabeigts: %s", status, result.pabeigts)

    def sanem(msg):
        #while True:
            #txt = rinda.get()
            #burto.set()
        try:
            rospy.loginfo("Saņemts: "+msg.data)#saņemtais teksts
            klients.send_goal(BurtotGoal(teksts=msg.data), done_cb=pabeigts)
                #klients.wait_for_result()#gaida līdz mērķis sasniegts
                
            statuss = klients.get_state()
            rez = klients.get_result()
            if statuss in (GoalStatus.SUCCEEDED, GoalStatus.PREEMPTED):
                rospy.loginfo(f"statuss: {statuss}, pabeigts: {rez.pabeigts}")
            else: #ja burtošana atcelta
                rospy.logerr(f"Burta atveide pārtraukta. Statuss: {statuss}, kļūda: {klients.get_goal_status_text()}")
        except Exception: #lai 1 neizdevies burts neaptur visu izvadi
            rospy.logerr(f"Neizdevās nosūtīt burtu: {traceback.format_exc()}")
            #finally:
                #burto.clear()
 

        #rinda.put(msg.data)
    
    """
    def partraukt(msg):
        try:
            while True:
                rinda.get_nowait()
        except queue.Empty:
            pass
        if burto.is_set():
            rospy.loginfo("Burtošana pārtraukta")
            klients.cancel_goal()
    """

    #threading.Thread(target=sutagaida, daemon=True).start()
    rospy.Subscriber('/burtot/teksts', String, sanem)#sāk sekot Ros tēmai '/burtot/teksts', kas komunicē ar simbolu virknes tipa mainīgo. Saņemtos datus apstrādā ar f-ciju sanem()
    #rospy.Subscriber('/burtot/partraukt', Empty, partraukt)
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
