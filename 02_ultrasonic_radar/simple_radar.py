from radar_api import RadarWindow
import time

# Create our Radar Visualizer window (It automatically connects to the ESP32!)
# max_distance_cm sets how far our radar screen can "see"
radar = RadarWindow(max_distance_cm=100)

# We will keep a list of "blips" (objects the ultrasonic sensor found)
blips = []

# Keeps track of where the servo is currently pointing
current_angle = 90

print("Radar is running! Press the X on the window to stop.")

# --- The Main Animation Loop ---
# This loop runs 60 times a second. It asks the API for new data
# from the ESP32, clears the screen, and draws everything from scratch.
while True:
    
    # 1. Clear the screen (paint it black)
    radar.clear_screen(color=(0, 0, 0))
    
    # 2. Draw the cool green radar background grid
    radar.draw_grid(grid_color=(0, 80, 0), text_color=(0, 255, 0))
    
    # 3. Get any new distance readings from the ESP32
    # Returns a list of (angle, distance) pairs
    new_data = radar.get_new_data()
    
    # Process the new data
    for angle, distance in new_data:
        current_angle = angle
        
        # If we found an object (distance > 0), add it to our blips list
        # We also save the exact time we saw it, so we can make it fade away later!
        if distance > 0:
            blips.append({"angle": angle, "dist": distance, "time": time.time()})
            
    # 4. Draw the sweeping scanner line
    radar.draw_scanner(current_angle, color=(0, 255, 0))
    
    # 5. Draw all our red blips!
    for blip in blips:
        # Figure out how old the blip is
        age_in_seconds = time.time() - blip["time"]
        
        # If it's newer than 1.5 seconds, draw it
        if age_in_seconds < 1.5:
            # Math trick: Make the red color fade out as it gets older
            intensity = int(255 * (1.0 - (age_in_seconds / 1.5)))
            
            # Draw a circle on the radar! (Red gets darker over time)
            radar.draw_blip(blip["angle"], blip["dist"], color=(intensity, 0, 0), size=6)
            
    # 6. Clean up old blips from our list so it doesn't get too big and slow down
    blips = [b for b in blips if (time.time() - b["time"]) < 1.5]

    # --- Fun Extras! ---
    # You can easily draw custom text on the radar screen
    radar.draw_text("Sector 4", angle=45, distance=80, color=(0, 200, 255))
    
    # You can also draw lines using polar coordinates!
    radar.draw_line(start_angle=0, start_dist=50, end_angle=180, end_dist=50, color=(255, 255, 0))

    # 7. Update the window with everything we just drew.
    # If this returns False, the user clicked the 'X' to close the window.
    is_running = radar.update_window()
    if not is_running:
        break

print("Radar shut down.")
