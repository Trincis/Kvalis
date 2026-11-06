<?xml version="1.0"?>
<launch>

    xml <!--sāknējamie mezgli -->
    <node pkg="real" type="action_server" name="action_server" output="screen"/>
    <node pkg="real" type="action_client" name="action_client" output="screen"/>

    <include file="$(find sr_robot_launch)/launch/load_robot_description.launch">
        <arg name="side" value="right"/>
        <arg name="hand_type" value="hand_e"/>
        <arg name="hand_version" value="E3M5"/>
        <arg name="fingers" value="th,ff,mf,rf,lf"/>
        <arg name="tip_sensors" value="pst"/>
        <arg name="mid_sensors" value="none"/>
        <arg name="prox_sensors" value="none"/>
        <arg name="palm_sensor" value="none"/>
        <arg name="arm" value="false"/>
        <arg name="sim" value="true"/>
        <arg name="initial_z" value="0.0"/>
        <arg name="initial_y" value="0.0"/>
        <arg name="initial_yaw" value="0.0"/>
    </include>

    <include file="$(find sr_robot_launch)/launch/srhand.launch">
        <arg name="sim" value="true"/>
    </include>

</launch>
