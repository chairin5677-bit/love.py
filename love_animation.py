import os
import time
import sys

def clear_screen():
    """Clear the console screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_heart(scale=1.0):
    """Print a heart shape with animation"""
    heart = [
        "  ❤️  ❤️  ",
        " ❤️❤️❤️❤️❤️ ",
        "❤️❤️❤️❤️❤️❤️❤️",
        "❤️❤️❤️❤️❤️❤️❤️",
        " ❤️❤️❤️❤️❤️❤️ ",
        "  ❤️❤️❤️❤️❤️  ",
        "   ❤️❤️❤️    ",
        "    ❤️     "
    ]
    return heart

def beating_heart_animation(duration=10):
    """Animate a beating heart"""
    heart = print_heart()
    frames = [
        ["  ❤️  ❤️  ", " ❤️❤️❤️❤️❤️ ", "❤️❤️❤️❤️❤️❤️❤️", "❤️❤️❤️❤️❤️❤��❤️", " ❤️❤️❤️❤️❤️❤️ ", "  ❤️❤️❤️❤️❤️  ", "   ❤️❤️❤️    ", "    ❤️     "],
        ["   ❤️❤️   ", "  ❤️❤️❤️❤️  ", " ❤️❤️❤️❤️❤️ ", " ❤️❤️❤️❤️❤️ ", "  ❤️❤️❤️❤️  ", "   ❤️❤️❤️   ", "    ❤️❤️    ", "     ❤️    "],
    ]
    
    start_time = time.time()
    while time.time() - start_time < duration:
        for frame in frames:
            clear_screen()
            print("\n" * 5)
            for line in frame:
                print(f"{line:^40}")
            print("\n" * 3)
            print("I LOVE YOU ❤️".center(40))
            time.sleep(0.3)

def ascii_heart_animation(duration=10):
    """Animate an ASCII art heart"""
    heart_frames = [
        # Big heart
        [
            "  ❤️ ❤️  ",
            " ❤️❤️❤️❤️ ",
            "❤️❤️❤️❤️❤️",
            "❤️❤️❤️❤️❤️",
            " ❤️❤️❤️❤️ ",
            "  ❤️❤️❤️  ",
            "   ❤️❤️   ",
            "    ❤️    "
        ],
        # Medium heart
        [
            "   ❤️   ",
            "  ❤️❤️  ",
            " ❤️❤️❤️ ",
            " ❤️❤️❤️ ",
            "  ❤️❤️  ",
            "   ❤️❤️  ",
            "    ❤️   ",
        ],
    ]
    
    start_time = time.time()
    frame_index = 0
    while time.time() - start_time < duration:
        frame = heart_frames[frame_index % len(heart_frames)]
        clear_screen()
        print("\n" * 6)
        for line in frame:
            print(f"{line:^40}")
        print("\n" * 4)
        print("💕 Love Animation 💕".center(40))
        time.sleep(0.5)
        frame_index += 1

def floating_hearts(duration=10):
    """Animate floating hearts"""
    clear_screen()
    start_time = time.time()
    positions = list(range(0, 40))
    frame = 0
    
    while time.time() - start_time < duration:
        clear_screen()
        print("\n" * 2)
        
        for i in range(5):
            pos = (positions[i] + frame) % 40
            print(" " * pos + "❤️")
        
        print("\n" * 8)
        print("LOVE YOU".center(40))
        time.sleep(0.1)
        frame += 1

def rainbow_text(text, duration=5):
    """Animate text with rainbow effect"""
    colors = ['❤️', '🧡', '💛', '💚', '💙', '💜']
    start_time = time.time()
    color_index = 0
    
    while time.time() - start_time < duration:
        clear_screen()
        print("\n" * 10)
        
        colored_text = ""
        for i, char in enumerate(text):
            colored_text += colors[(i + color_index) % len(colors)]
        
        print(colored_text.center(40))
        print("\n" * 10)
        time.sleep(0.2)
        color_index += 1

def main():
    """Main menu for love animations"""
    while True:
        clear_screen()
        print("\n" + "="*50)
        print("    💕 LOVE ANIMATION CODE 💕".center(50))
        print("="*50 + "\n")
        print("Choose an animation:")
        print("1. Beating Heart (10 seconds)")
        print("2. Floating Hearts (10 seconds)")
        print("3. Rainbow Love Text (5 seconds)")
        print("4. ASCII Heart Animation (10 seconds)")
        print("0. Exit")
        print("\n" + "="*50)
        
        choice = input("\nEnter your choice (0-4): ").strip()
        
        if choice == '1':
            beating_heart_animation(10)
        elif choice == '2':
            floating_hearts(10)
        elif choice == '3':
            rainbow_text("I LOVE YOU ❤️", 5)
        elif choice == '4':
            ascii_heart_animation(10)
        elif choice == '0':
            clear_screen()
            print("\n" * 5)
            print("GOODBYE! 💕".center(40))
            print("\n" * 5)
            break
        else:
            print("\nInvalid choice! Please try again.")
            time.sleep(2)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        clear_screen()
        print("\n" * 5)
        print("Animation stopped. Goodbye! 💕".center(40))
        print("\n" * 5)
