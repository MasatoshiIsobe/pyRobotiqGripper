# ===============================================
# Direct TCP support for ToolComm_Forwarder_URCap
# Added by Nihon Binary Co., Ltd., 2026
# Licensed under the MIT License
# ===============================================

import sys
import os
import time
import serial
import pyrobotiqgripper

def main():
    ROBOT_IP = "192.168.1.10"
    PORT = 54321
    SLAVE_ADDRESS = 9
    
    connection_url = f"socket://{ROBOT_IP}:{PORT}"
    print(f"Connecting to {connection_url}...")

    try:
        gripper = pyrobotiqgripper.RobotiqGripper(connection_url, slaveAddress=SLAVE_ADDRESS)
        time.sleep(1)
        
        print("Activating gripper...")
        gripper.activate()
        time.sleep(1)
        
        print("Closing...")
        gripper.close()
        time.sleep(1)
        
        print("Opening...")
        gripper.open()
        time.sleep(1)
        
        print("Goto 128...")
        gripper.goTo(128, 0, 64)
        time.sleep(1)
        
        print("Success!")

    except Exception as e:
        print(f"Failed to control gripper: {e}")

if __name__ == "__main__":
    main()