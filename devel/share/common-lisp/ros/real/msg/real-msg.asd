
(cl:in-package :asdf)

(defsystem "real-msg"
  :depends-on (:roslisp-msg-protocol :roslisp-utils :actionlib_msgs-msg
               :std_msgs-msg
)
  :components ((:file "_package")
    (:file "BurtotAction" :depends-on ("_package_BurtotAction"))
    (:file "_package_BurtotAction" :depends-on ("_package"))
    (:file "BurtotActionFeedback" :depends-on ("_package_BurtotActionFeedback"))
    (:file "_package_BurtotActionFeedback" :depends-on ("_package"))
    (:file "BurtotActionGoal" :depends-on ("_package_BurtotActionGoal"))
    (:file "_package_BurtotActionGoal" :depends-on ("_package"))
    (:file "BurtotActionResult" :depends-on ("_package_BurtotActionResult"))
    (:file "_package_BurtotActionResult" :depends-on ("_package"))
    (:file "BurtotFeedback" :depends-on ("_package_BurtotFeedback"))
    (:file "_package_BurtotFeedback" :depends-on ("_package"))
    (:file "BurtotGoal" :depends-on ("_package_BurtotGoal"))
    (:file "_package_BurtotGoal" :depends-on ("_package"))
    (:file "BurtotResult" :depends-on ("_package_BurtotResult"))
    (:file "_package_BurtotResult" :depends-on ("_package"))
  ))