from helper_functions import camera, computer_vision,sensehat
import time
    ### TO-DO: You may require more imports    

def main():
    camera_i = camera.get_camera() #DO NOT MODIFY, function call must work as is 
    sense = sensehat.get_sensehat() #DO NOT MODIFY, function call must work as is 
    
    response = input("Take a new background image? (y/n): ").lower()
    take_background_image = (response == 'y')

    if take_background_image:
        countdown = 10
        preview = False
        camera.capture_image(camera_i,"data/images/background.jpg", countdown_time=countdown, preview=preview) #DO NOT MODIFY, function call must work as is 
    
    arm_response = input("Arm the security system? (y/n): ").lower()
    arm_system = (arm_response == 'y')

    if arm_system:
        interval_input = input("Enter monitoring interval in seconds ")
        interval = int(interval_input)
    
        t1_input = input("Enter sensitivity threshold t1 (enter as a percentage): ")
        t1 = float(t1_input)
        
        for i in range(10, 0, -1):
            print(f"Armed in {i} seconds...")
            time.sleep(1)
        print("System armed and monitoring")
       
        count = 0
        while True: #DO NOT MODIFY, function call must work as is 
            camera.capture_image(camera_i,"data/images/image%s.jpg" % count, countdown_time=interval) #DO NOT MODIFY, function call must work as is 
            person_detected = computer_vision.person_detected("data/images/background.jpg","data/images/image%s.jpg" % count, t1)  #DO NOT MODIFY, function call must work as is 
            if person_detected: #DO NOT MODIFY, function call must work as is 
                print("Person Detected") #DO NOT MODIFY, function call must work as is 
                sensehat.alarm(sense,interval)  #DO NOT MODIFY, function call must work as is 
            else:
                print("No Person Detected") #DO NOT MODIFY, function call must work as is 
            count += 1


if __name__ == "__main__":
    main()
