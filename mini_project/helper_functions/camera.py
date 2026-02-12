import time
from picamera2 import Picamera2
# returns camera instance
def get_camera():
    cam = Picamera2()
    config = cam.create_preview_configuration()
    cam.configure(config)
    cam.start()
    return cam

# Takes in camera instance and preview time
# displays camera preview for the indicated amount of time
def camera_preview(camera, preveiw_time):
    camera.show_preview()
    time.sleep(preview_time)
    camera.hide_preview()
    
# Takes in camera instance, output image location, countdown time and preview Boolean
# If preview is true, preview is started
# The code waits the indicated countdown time before the image is taken and stored in the indicated location
# the preview is stopped if it was started
def capture_image(camera,image_out_location, countdown_time = 0, preview = False ):
    if preview:
        camera.show_preview()
        
    for i in range(countdown_time, 0, -1):
            print(f"Taking photo in {i} seconds...")
            time.sleep(1)
    
    camera.capture_file(image_out_location)
    
    if preview:
        camera.hide_preview()
        
# Takes in camera instance, output video location, video length, countdown time and preview Boolean
# If preview is true, preview is started
# The code waits the indicated countdown time before the video is taken for the indicated amount of time 
# and stored in the indicated location
# the preview is stopped if it was started
def capture_video(camera,video_out_location, video_length, countdown_time = 0, preview = False):
    if preview:
        camera.start_preview()
    
    time.sleep(countdown_time)
    
    camera.start_recording(video_out_location)
    time.sleep(video_length)
    camera.stop_recording()
    
    if preview:
        camera.stop_preview()

