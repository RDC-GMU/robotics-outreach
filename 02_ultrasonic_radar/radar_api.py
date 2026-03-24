import pygame
import serial
import serial.tools.list_ports
import math
import sys

class RadarWindow:
    """
    A simple, beginner-friendly API for drawing a Radar screen using Pygame.
    It automatically handles connecting to the ESP32 and translating 
    Angles and Distances into on-screen X and Y coordinates!
    """
    
    def __init__(self, max_distance_cm=100, width=800, height=400):
        self.max_dist = max_distance_cm
        self.width = width
        self.height = height
        
        # 1. Connect to the ESP32
        self.ser = self._connect_serial()
        
        # 2. Setup the Pygame Window
        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Ultrasonic Radar")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 24)
        
    def _connect_serial(self):
        """Automatically finds and connects to the ESP32."""
        ports = serial.tools.list_ports.comports()
        if not ports:
            print("No serial ports found! Is your ESP32 connected via USB?")
            sys.exit(1)
            
        if len(ports) == 1:
            port = ports[0].device
            print(f"Auto-selected port: {port}")
        else:
            print("Available ports:")
            for i, p in enumerate(ports):
                print(f"{i}: {p.device} - {p.description}")
            try:
                choice = int(input("Select port number: "))
                port = ports[choice].device
            except (ValueError, IndexError):
                print("Invalid choice. Exiting.")
                sys.exit(1)
                
        print(f"Connecting to {port} at 115200 baud...")
        try:
            return serial.Serial(port, 115200, timeout=0.1)
        except serial.SerialException as e:
            print(f"Failed to open port {port}: {e}")
            sys.exit(1)

    def get_new_data(self):
        """
        Reads data from the ESP32.
        Returns a list of (angle, distance) tuples received since you last checked.
        """
        new_data = []
        if self.ser is None:
            return new_data
            
        try:
            while self.ser.in_waiting:
                line = self.ser.readline().decode('utf-8', errors='ignore').strip()
                if line.startswith("RADAR:"):
                    try:
                        data_parts = line.split(":")[1].split(",")
                        angle = int(data_parts[0])
                        distance = float(data_parts[1])
                        new_data.append((angle, distance))
                    except (ValueError, IndexError):
                        pass # Ignore garbled messages
        except OSError:
            print("Serial connection lost.")
            self.ser = None
            
        return new_data

    # ==========================================
    # EASY DRAWING API
    # ==========================================

    def clear_screen(self, color=(0, 0, 0)):
        """Fills the whole screen with a color. Default is Black."""
        self.screen.fill(color)

    def polar_to_xy(self, angle, distance):
        """Converts an (angle, distance) into computer (X, Y) pixels."""
        # Cap distance for drawing purposes
        draw_dist = min(distance, self.max_dist)
        rad = math.radians(angle)
        
        # Scale the distance to fit on the screen height
        scaled_dist = (draw_dist / self.max_dist) * self.height
        
        # Calculate X and Y
        x = int(self.width // 2 + scaled_dist * math.cos(rad))
        y = int(self.height - scaled_dist * math.sin(rad))
        return x, y

    def draw_grid(self, grid_color=(0, 80, 0), text_color=(0, 255, 0)):
        """Draws the retro green radar arcs and angle lines."""
        center = (self.width // 2, self.height)
        
        # Draw 4 distance arcs
        for i in range(1, 5):
            r = int(self.height * (i / 4))
            pygame.draw.arc(self.screen, grid_color, 
                            (center[0] - r, center[1] - r, r * 2, r * 2), 
                            0, math.pi, 2)
            
            # Draw distance labels (e.g., 25cm, 50cm, etc.)
            dist_val = int(self.max_dist * (i / 4))
            y_pos = self.height - r
            text = self.font.render(f"{dist_val}cm", True, text_color)
            self.screen.blit(text, (center[0] + 5, y_pos))

        # Draw angle lines (every 30 degrees)
        for angle in range(0, 181, 30):
            x, y = self.polar_to_xy(angle, self.max_dist)
            pygame.draw.line(self.screen, grid_color, center, (x, y), 2)
            
            # Text for angles
            text = self.font.render(f"{angle}°", True, text_color)
            text_rect = text.get_rect(center=(x, y - 15))
            self.screen.blit(text, text_rect)

    def draw_scanner(self, current_angle, color=(0, 255, 0), thickness=4):
        """Draws the bright sweeping line of the radar."""
        center = (self.width // 2, self.height)
        x, y = self.polar_to_xy(current_angle, self.max_dist)
        pygame.draw.line(self.screen, color, center, (x, y), thickness)

    def draw_blip(self, angle, distance, color=(255, 0, 0), size=6):
        """Draws a dot at a specific angle and distance."""
        # Only draw if it's within our max distance
        if distance <= self.max_dist:
            x, y = self.polar_to_xy(angle, distance)
            pygame.draw.circle(self.screen, color, (x, y), size)

    def draw_text(self, text, angle, distance, color=(255, 255, 255)):
        """Writes custom text at a specific angle and distance."""
        x, y = self.polar_to_xy(angle, distance)
        text_surface = self.font.render(str(text), True, color)
        text_rect = text_surface.get_rect(center=(x, y))
        self.screen.blit(text_surface, text_rect)

    def draw_line(self, start_angle, start_dist, end_angle, end_dist, color=(255, 255, 0), thickness=2):
        """Draws a custom line between two polar coordinates."""
        x1, y1 = self.polar_to_xy(start_angle, start_dist)
        x2, y2 = self.polar_to_xy(end_angle, end_dist)
        pygame.draw.line(self.screen, color, (x1, y1), (x2, y2), thickness)

    def update_window(self):
        """
        Shows the drawings on the screen and limits the framerate.
        Returns False if the user closed the window.
        """
        pygame.display.flip()
        self.clock.tick(60) # 60 frames per second
        
        # Check if the user clicked the X button to close the window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                if self.ser:
                    self.ser.close()
                pygame.quit()
                return False
                
        return True
