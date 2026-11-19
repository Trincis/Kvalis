<?xml version="1.0"?>
<launch>

    xml <!--sāknējamie mezgli -->
    <node pkg="real" type="burtosana_server.py" name="action_server" output="screen"/>
    <node pkg="real" type="burtosana_client.py" name="action_client" output="screen"/>

</launch>
