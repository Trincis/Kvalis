import roslibpy

client = roslibpy.Ros(host='localhost', port=9090)
client.run()

print("Vai ROS ir pieslēdzies? ", client.is_connected)
client.terminate()
