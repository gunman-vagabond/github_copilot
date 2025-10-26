# -*- coding: utf-8 -*-
import tkinter as tk
from time import strftime

class GunmanClock:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Gunman Clock")
        self.root.configure(bg='black')
        
        # ASCII art of gunman
        self.gunman = [
            "   __  ",
            " _|__|_",
            "b (@@) ",
            " V|--|>",
            "  //T| "
        ]
        
        # Display gunman
        self.gunman_label = tk.Label(
            self.root,
            text='\n'.join(self.gunman),
            font=('Courier', 14),
            fg='#ff9900',
            bg='black'
        )
        self.gunman_label.pack(pady=(10, 5))
        
        # Display clock
        self.clock_label = tk.Label(
            self.root,
            font=('Courier', 36),
            fg='#ff9900',
            bg='black'
        )
        self.clock_label.pack(pady=(5, 10))
        
        self.update_clock()
        
    def update_clock(self):
        """Update the clock display every second"""
        time_string = strftime('%H:%M:%S')
        self.clock_label.config(text=time_string)
        self.root.after(1000, self.update_clock)
        
    def run(self):
        """Start the clock application"""
        self.root.mainloop()

if __name__ == "__main__":
    app = GunmanClock()
    app.run()
