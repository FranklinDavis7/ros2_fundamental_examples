#! /usr/bin/env python3 
"""
 Description:Hello World message to a topic 

--------
Publishing Topics:
    The channel containing the "Hello World" messagges
    /py_talk - std-msgs/String
Subscritpion Topics:
    None
-----
Author:Franklin Davis Achandy

"""
import rclpy
from rclpy.node  import Node 
from std_msgs.msg import String 

class Minimal_Publisher(Node):
    """Create a publisher Node """
    def __init__(self):
        """Create a custom node class for publishing messages"""

        #Initialize node with name

        super().__init__('py_publisher')

        #Create a publisher on the topic  with queue size of 10 messages 
        self.publisher =self.create_publisher(String,'/py_talk',10)

        #create a timer with a period of 0.5 secs  to trigger publishing of message 
        timer_period=0.5
        self.timer = self.create_timer(timer_period,self.timer_callback)
        
        #Initialiaze a counter variable 
        self.i=0
    def timer_callback(self):
        """
            Callback function executed periodically by timer 
        """
        #Create  a new String message object
        msg=String()
        msg.data = 'Hello World: %d' % self.i
        self.publisher.publish(msg)
        self.get_logger().info('Publishing:  %s ' % msg.data)
        self.i+=1

def main(args=None):
    rclpy.init(args=args)
    minimal_publisher=Minimal_Publisher()
    rclpy.spin(minimal_publisher)
    minimal_publisher.destory_node()
    rclpy.shutdown()

if __name__=='__main__':
    main()





