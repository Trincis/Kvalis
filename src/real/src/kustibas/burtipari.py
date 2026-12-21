#!/usr/bin/env python3
"""
Programma izveidota: kkad oktobrī lkm

Programma nodrošina uz robota plaukstas izvadi vai 
"""
import rospy
import numpy as np
from sr_robot_commander.sr_hand_commander import SrHandCommander
import pazinojumi.zinojumi as zino

class Plauksta:
    def __init__(self):
        try:
            self.hand_commander = SrHandCommander(name="right_hand")
        except rospy.ROSInterruptException:
            raise
        except (rospy.ROSException, RuntimeError) as e:
            raise zino.KustibaKluda("Neizdevās savienojums ar roboizēto plaukstu. Vai move_group/simulācija palaista?") from e

    def pirksti_kratit(self):
        try:
            locvert = self.hand_commander.get_current_state() #{'loc_nos': vert}
            for i in range(6):
                for l, v in reversed(locvert.items()):
                    if l in ("rh_RFJ3", "rh_MFJ3", "rh_FFJ3"):
                        locvert[l] = v + ((-1)**i * np.sin(np.pi/2))
                        self.hand_commander.move_to_joint_value_target_unsafe(locvert, 0.5)
        except rospy.ROSInterruptException:
            raise
        except rospy.ROSException as e:
            raise zino.KustibaKluda(f"Ziņojums par cipariem tālāk neizdevās: {e}") from e

    def plaukstu_kratit(self):
        try:
            locvert = self.hand_commander.get_current_state()
            print(str(locvert))

            for i in range(4):
                for l, v in locvert.items():
                    if l == "rh_WRJ1":
                        locvert[l] = v + ((-1)**i * np.sin(np.pi/2))
                        self.hand_commander.move_to_joint_value_target_unsafe(locvert, 0.5)
        except rospy.ROSInterruptException:
                raise
        except rospy.ROSException as e:
                raise zino.KustibaKluda(f"Ziņojums par burtiem tālāk neizdevās: {e}") from e
        


if __name__=="__main__":
    rospy.init_node("plauksta", anonymous=True)
    p = Plauksta()
    
    k = 1
    while k:
        k = input("1 - pirksti, 2 - plauksta, 0 - iziet")
        
        if k == "1":
            p.pirksti_kratit()
        elif k == "2":
            p.plaukstu_kratit()
        else:
            break
