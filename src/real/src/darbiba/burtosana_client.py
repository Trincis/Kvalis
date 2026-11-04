import rospy
import actionlib
from std_msgs.msg import String
from real.msg import BurtotAction, BurtotGoal

def main(teksts):
    rospy.init_node("burtot_klients")
    klients = actionlib.SimpleActionClient("burtojam", BurtotAction)
    klients.wait_for_server()

    def pabeigts(status, result):
        rospy.loginfo("statuss: %s, pabeigts: %s", status, result.pabeigts)

    def sanem(msg):
        rospy.loginfo("Saņemts: "+msg.data)
        klients.send_goal(BurtotGoal(teksts=msg.data), done_cb=pabeigts)
    
    rospy.Subscriber('/burtot/teksts', String, sanem)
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
