#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"

using namespace std::chrono_literals;

class PublisherNode : public rclcpp::Node
{
public:
    PublisherNode()
    : Node("publisher")
    {
        publisher_ =
            create_publisher<std_msgs::msg::String>("chatter", 10);

        timer_ =
            create_wall_timer(
                1s,
                std::bind(&PublisherNode::sendMessage, this));
    }

private:
    void sendMessage()
    {
        std_msgs::msg::String msg;

        msg.data = "Hello ROS2";

        publisher_->publish(msg);
    }

    rclcpp::Publisher<std_msgs::msg::String>::SharedPtr publisher_;

    rclcpp::TimerBase::SharedPtr timer_;
};

int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);

    auto node = std::make_shared<PublisherNode>();

    rclcpp::spin(node);

    rclcpp::shutdown();
}