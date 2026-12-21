#!/usr/bin/env python3
"""
06.10.2026

Programma nodrošina teksta atveidošanu uz robotizētas plaukstas nosūtot atbilstošas komandas robotizētajai plaukstai.

Pēdējās izmaiņas: 19.11.2026 - komentāri, loginfo par simbola nepazīšanu

Autors: Katrīna Anna Graudiņa, kg21076
"""
#Zīmju valodas žestu veikšana
import rospy
from std_msgs.msg import Header
from sr_robot_commander.sr_hand_commander import SrHandCommander
import yaml
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
import moveit_commander 
import numpy as np
from geometry_msgs.msg import Pose
from copy import deepcopy
from moveit_msgs.msg import RobotTrajectory

import pazinojumi.zinojumi as zino

#rospy.init_node("zimes", anonymous=True)

class Tveriens:
#konstruktors
    def __init__(self):
        try:
            self.hand_commander = SrHandCommander(name='right_hand')
        except rospy.ROSInterruptException:
            raise
        except (rospy.ROSException, RuntimeError) as e:
            raise zino.KustibaKluda("Neizdevās savienojums ar robotizēto plaukstu (vai move_group/simulācija ir palaista?)") from e
        self.grasp_yaml = {}

    def _open_yaml(self):
        try:
            with open("/root/Kvalis/src/real/src/kustibas/zimes.yaml", encoding="utf-8") as config_file:
                self.grasp_yaml = yaml.load(config_file, Loader=yaml.FullLoader)
        except FileNotFoundError as e:
            raise zino.SatursKluda(f"Fails {e.filename} nav atrasts") from e
        except (OSError, UnicodeDecodeError) as e:
            raise zino.SatursKluda(f"Neizdevās nolasīt zimes.yaml saturu: {e}") from e
        except yaml.YAMLError as e:
            raise zino.SatursKluda("Fails zimes.yaml nav derīgs YAML saturs") from e

        if not all(k in self.grasp_yaml for k in ('locitavas', 'tverieni', 'kustibas')) or not isinstance(self.grasp_yaml, dict):
            raise zino.SatursKluda("Failā zimes.yaml trūkst kāda sadaļa ('locitavas', 'tverieni', 'kustibas')")

    """
    metode run(self)
     galvenā f-cija
     ielasa lietotāja ievadītos simbolus un izpilda tos uz rokas daktilajās zīmēs
    """
    def burtot(self, l):
        if not isinstance(l, str):
            raise ValueError(f"Burtošanai jāpadod simbolu virkne (str). Padots: {type(l).__name__}")
        self._open_yaml()

        c = None
        try:
            print()
            self.pozas_izpilde("atvert")
        
            ok = 1
        
            #while ok:
                #l = input("ievadiet frāzi: ")
            l = l.lower()
            for c in l:
                rospy.loginfo(f"Burts {c} sākts")
                if c in ('a', 'b', 'c', 'e', 'f', 'g', 'h', 'i', 'l', 'm', 'n', 'o', 'p', 'u', 'v', 'z', '0', '1', '2', '3', '4', '5'):
                    self.pozas_izpilde(c)
                    rospy.sleep(1.0)
                    self.pozas_izpilde("atvert")
                    rospy.sleep(0.5)
                elif c in ('ā', 'č', 'd', 'ē', 'ģ', 'ī', 'j', 'k' ,'ķ', 'ļ', 'ņ', 'r', 's', 'š', 't', 'ū', 'ž'):
                    self.kust_izpilde(c)
                    if c == 'r':
                        self.pozas_izpilde("rr")

                    self.pozas_izpilde("atvert")
                    rospy.sleep(0.5)
                elif c == '(': self.burts_cipars(1)
                elif c == ')': self.burts_cipars(2)
                else:
                    rospy.loginfo(f"nezināms simbols {c!r}")
                    rospy.sleep(0.2)
            #ko = input("1 - atkārtot, 0 - beigt: ")
            #ok = int(ko)
        except rospy.ROSInterruptException:
            raise
        except rospy.ROSException as e:
            kur = ""
            if c is None:
                kur = "Sākuma pozā"
            else:
                kur = f"simbolā {c!r}"
            raise zino.KustibaKluda(f"Kustība neizdevās ({kur}: {e})") from e
                
            
    """
    metode pozas_izpilde(self, grasp)
     nosūta komandu robotizētajai plaukstai sasniegt padotos locītavu leņķus
    """
    def pozas_izpilde(self, grasp):
        try:
            loc = len(self.grasp_yaml['locitavas'])
            vert = len(self.grasp_yaml['tverieni'][grasp])
            starp = loc != vert #vai vienāda garuma saraksti
        except (KeyError, TypeError) as e:
            raise zino.SatursKluda(f"Nav derīga poza ''{grasp}' ({e!r})")from e
        if starp:
            raise zino.SatursKluda(f"Pozai '{grasp}' ir {len(vert)}, bet {len(loc)} locītavu")
        
        tver = dict(zip(self.grasp_yaml['locitavas'], self.grasp_yaml['tverieni'][grasp]))
        self.hand_commander.move_to_joint_value_target_unsafe(tver, True, 1.0)
        
    """
    metode kust_izpilde(self, kust)
     nosūta robotizētajai plaukstai sasniedzamos trajektorijas punktus (pozas). 
    """
    def kust_izpilde(self, kust):
        trajektorija = JointTrajectory()

        trajektorija.header = Header()
        trajektorija.header.stamp = rospy.Time.now()

        trajektorija.joint_names = self.grasp_yaml['locitavas']

        trajektorija.points = []
#katram punktam, kas definēts zimes.yaml zem attiecīgā burta trajektorijas
#izveido trajektorijas punktu

        nr = None
        try:
            for nr, pts in enumerate(self.grasp_yaml['kustibas'][kust]):
                tp = JointTrajectoryPoint()
                if 'pose' in pts: #ja pilna pieraksta poza
                    tp.positions = list(self.grasp_yaml['tverieni'][pts['pose']])
                else:
                    base = list(trajektorija.points[-1].positions) #jaunās trajektorijas sākuma punkts
                    for loc, vert in pts['ppose'].items(): #ievieto mainītās locītavu vērtības
                        idx = self.grasp_yaml['locitavas'].index(loc) #atrod locītavas indeksu, lai var ievietot pozīciju pareizajā vietā
                        base[idx] = vert 
                    tp.positions = base
                if len(tp.positions) != len(self.grasp_yaml['locitavas']):
                    raise zino.SatursKluda(f"Kustības '{kust}' punktā {nr} ir {len(tp.positions)} vērtības, bet locītavas ir {len(self.grasp_yaml['locitavas'])}")
                
                tp.velocities = [0.0] * len(self.grasp_yaml['locitavas'])
                tp.accelerations = [0.0] * len(self.grasp_yaml['locitavas'])
                tp.time_from_start = rospy.Duration(pts['time'])
                trajektorija.points.append(tp)
        except (KeyError, IndexError, ValueError, TypeError) as e:
            raise zino.SatursKluda(f"Kļūda '{kust}' kustības punktā nr {nr} ({e!r})") from e

        self.hand_commander.run_joint_trajectory(trajektorija)

        rospy.sleep(0.5)

    """
    Metode burts_cipars(self, bc) norāda vai nākamie simboli ir burti vai cipari.
    Metode veidota robotizētās plaukstas kustību ierobežojumu un ciparu un burtu daktilemmu līdzību dēļ.
    """
    def burts_cipars(self, bc):
        locvert = self.hand_commander.get_current_state() #{'loc_nos': vert}

        if bc == 1: #nākamais būs cipars
            for i in range(4):
                for l, v in reversed(locvert.items()): #lai sāk kustību no zeltneša nevis rādītājpirksta
                    if l in ("rh_RFJ3", "rh_MFJ3", "rh_FFJ3"):
                        locvert[l] = v + ((-1)**i * np.sin(np.pi/2))
                        self.hand_commander.move_to_joint_value_target_unsafe(locvert, 0.5)

        elif bc == 2: #nākamais būs vārds
            self.pozas_izpilde('burts')
            for i in range(4):
                for l, v in locvert.items():
                    if l == "rh_WRJ1":
                        locvert[l] = v + ((-1)**i * np.sin(np.pi/2))
                        self.hand_commander.move_to_joint_value_target_unsafe(locvert, 0.5)

        else:
            raise ValueError(f"burts_cipars: nezināma vērtība {bc!r} (Jābūt 1 vai 2)")

if __name__=="__main__":
    t=Tveriens()
    t.burtot()
