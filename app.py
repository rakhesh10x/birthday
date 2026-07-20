#!/usr/bin/env python3
"""
=============================================================================
             ULTIMATE HACKER BIRTHDAY SURPRISE (24-BIT RGB EDITION)
=============================================================================
Author: Expert Python Developer & UI Designer
Description: An ultra-premium, cinematic terminal birthday surprise featuring:
             - 24-Bit TrueColor RGB smooth gradients
             - Windows winsound audio chimes (Happy Birthday melody!)
             - Digital Matrix code stream & Cyberpunk boot sequence
             - Interactive Candle Blow-Out ceremony
             - ASCII Fireworks explosion display
             - Floating starfield confetti & framed glowing card
Requirements: Python 3.x (Standard Library ONLY - no external packages)
=============================================================================
"""

import os
import sys
import time
import random

# Reconfigure stdout to UTF-8 on Windows to prevent UnicodeEncodeError
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

# Try importing winsound for 8-bit retro chimes on Windows
try:
    import winsound
    HAS_SOUND = True
except ImportError:
    HAS_SOUND = False

# =============================================================================
# CONFIGURATION & USER SETTINGS
# =============================================================================
TARGET_NAME = "CHANDANA"  # Change this to any name you'd like!

# Speed Multiplier (1.0 = normal cinematic timing, 0.5 = 2x speed)
SPEED = 1.0

# Sound Toggle (Set to True to play Happy Birthday chimes on Windows)
PLAY_AUDIO = True

# Windows Terminal VT100 ANSI activation
if os.name == 'nt':
    os.system('')

# =============================================================================
# 24-BIT RGB COLOR ENGINE & STYLING
# =============================================================================
def rgb(r, g, b):
    """Generates 24-bit RGB foreground ANSI escape sequence."""
    return f"\033[38;2;{r};{g};{b}m"

class Color:
    RESET       = "\033[0m"
    BOLD        = "\033[1m"
    DIM         = "\033[2m"
    ITALIC      = "\033[3m"
    UNDERLINE   = "\033[4m"
    
    # 24-Bit Curated Palette
    NEON_PINK   = rgb(255, 20, 147)
    HOT_PINK    = rgb(255, 105, 180)
    PASTEL_PINK = rgb(255, 182, 193)
    GOLD        = rgb(255, 215, 0)
    AMBER       = rgb(255, 191, 0)
    CYAN        = rgb(0, 255, 255)
    DEEP_CYAN   = rgb(0, 180, 216)
    MINT        = rgb(114, 239, 221)
    PURPLE      = rgb(186, 85, 211)
    BRIGHT_GREEN= rgb(57, 255, 20)
    WHITE       = rgb(255, 255, 255)
    SOFT_GRAY   = rgb(170, 170, 170)

def gradient_text(text, start_rgb, end_rgb):
    """Applies a smooth color gradient across a line of text."""
    result = ""
    length = max(len(text), 1)
    r1, g1, b1 = start_rgb
    r2, g2, b2 = end_rgb
    for i, char in enumerate(text):
        t = i / length
        r = int(r1 + (r2 - r1) * t)
        g = int(g1 + (g2 - g1) * t)
        b = int(b1 + (b2 - b1) * t)
        result += f"{rgb(r, g, b)}{char}"
    return result + Color.RESET

# =============================================================================
# RETRO AUDIO ENGINE (HAPPY BIRTHDAY MELODY)
# =============================================================================
def play_note(freq, duration_ms):
    """Plays a single frequency beep if audio is supported and enabled."""
    if HAS_SOUND and PLAY_AUDIO:
        try:
            winsound.Beep(int(freq), int(duration_ms * SPEED))
        except Exception:
            pass
    else:
        time.sleep((duration_ms / 1000.0) * SPEED)

def play_happy_birthday_tune():
    """Plays a short retro Happy Birthday melody."""
    notes = [
        (264, 250), (264, 250), (297, 500), (264, 500), (352, 500), (330, 1000),
        (264, 250), (264, 250), (297, 500), (264, 500), (396, 500), (352, 1000),
        (264, 250), (264, 250), (528, 500), (440, 500), (352, 500), (330, 500), (297, 800),
        (466, 250), (466, 250), (440, 500), (352, 500), (396, 500), (352, 1000)
    ]
    for freq, dur in notes:
        play_note(freq, dur * 0.8)

# =============================================================================
# HELPER ANIMATIONS
# =============================================================================
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def sleep(seconds):
    time.sleep(seconds * SPEED)

def typewriter(text, delay=0.03, color=Color.RESET, new_line=True):
    sys.stdout.write(color)
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay * SPEED * random.uniform(0.7, 1.2))
    if new_line:
        sys.stdout.write("\n")
    sys.stdout.write(Color.RESET)
    sys.stdout.flush()

def animated_progress_bar(label, duration=2.0, width=32):
    """Renders a sleek glowing RGB progress bar."""
    sys.stdout.write(f"  {Color.WHITE}+ {label.ljust(28)}{Color.RESET} ")
    steps = 40
    step_delay = (duration * SPEED) / steps

    for i in range(steps + 1):
        percent = int((i / steps) * 100)
        filled = int((width * i) / steps)
        
        # Color transition from Cyan -> Pink -> Gold
        bar_chars = "=" * filled + "-" * (width - filled)
        colored_bar = gradient_text(bar_chars, (0, 255, 255), (255, 105, 180))
        
        output = f"\r  {Color.WHITE}+ {label.ljust(28)}{Color.RESET} [{colored_bar}] {Color.GOLD}{percent:3d}%{Color.RESET}"
        sys.stdout.write(output)
        sys.stdout.flush()
        
        pause = step_delay * random.uniform(0.4, 1.5) if 20 < percent < 80 else step_delay
        time.sleep(pause)
    sys.stdout.write("\n")

def matrix_rain_effect(duration=1.8):
    """Displays a fast Matrix digital rain cascade."""
    chars = "0101010101ABCDEFGHIJKLMNOPQRSTUVWXYZ@#$%&*+~"
    end_time = time.time() + (duration * SPEED)
    width = 72
    
    while time.time() < end_time:
        line = "".join(
            f"{Color.BRIGHT_GREEN}{random.choice(chars)}{Color.RESET}" if random.random() < 0.35 
            else f"{Color.MINT}{random.choice(chars)}{Color.RESET}" if random.random() < 0.15 
            else " " for _ in range(width)
        )
        print("  " + line)
        sys.stdout.flush()
        time.sleep(0.04 * SPEED)

def firework_burst():
    """Renders an animated fireworks explosion in ASCII."""
    frames = [
        ["       .       ", "       |       ", "     --o--     ", "       |       ", "       .       "],
        ["     .  *  .   ", "   *   \\ | /   *", "  --  (*)  -- ", "   *   / | \\   *", "     .  *  .   "],
        ["   *  +  *  ", " +  * * *  + ", "* * (!!!) * *", " +  * * *  + ", "   *  +  *  "],
        ["   .   *   .   ", " .   .   .   . ", "   *   *   *  ", " .   .   .   . ", "   .   *   .   "]
    ]
    
    colors = [(255, 215, 0), (255, 20, 147), (0, 255, 255), (57, 255, 20)]
    
    for idx, frame in enumerate(frames):
        color = colors[idx % len(colors)]
        clear_screen()
        print("\n\n")
        for line in frame:
            print("                       " + gradient_text(line, color, (255, 255, 255)))
        sys.stdout.flush()
        time.sleep(0.25 * SPEED)

# =============================================================================
# SCENE 1: HACKER BOOT & NEURAL SCAN
# =============================================================================
def scene_1_boot():
    clear_screen()
    header = "+--------------------------------------------------------------------------+"
    title  = "|           CYBERNETIC NEURAL INTERFACE v10.4 [CHANDANA EDITION]           |"
    footer = "+--------------------------------------------------------------------------+"
    
    print(gradient_text(header, (0, 255, 255), (255, 105, 180)))
    print(gradient_text(title,  (0, 255, 255), (255, 215, 0)))
    print(gradient_text(footer, (0, 255, 255), (255, 105, 180)))
    print()
    sleep(0.4)

    typewriter(">> [SYS_BOOT] Initiating secure connection to Friendship Core...", 0.02, Color.MINT)
    typewriter(">> [SYS_BOOT] Calibrating high-resolution joy sensors...", 0.02, Color.MINT)
    typewriter(">> [SYS_BOOT] Bypassing mundane everyday routines...", 0.02, Color.MINT)
    print()
    sleep(0.5)

    matrix_rain_effect(duration=1.5)
    print("\n" + Color.GOLD + Color.BOLD + ">> TARGET IDENTIFIED: " + Color.NEON_PINK + f"OPERATIVE {TARGET_NAME}" + Color.RESET)
    sleep(1.2)

# =============================================================================
# SCENE 2: SYSTEM DIAGNOSTICS & VERIFICATION
# =============================================================================
def scene_2_diagnostics():
    clear_screen()
    
    banner = f"""
  {gradient_text("  ____  ██╗██████╗ ████████╗██╗  ██╗██████╗   █████╗ ██╗   ██╗", (255, 20, 147), (0, 255, 255))}
  {gradient_text("  ██╔██╗██║██╔══██╗╚══██╔══╝██║  ██║██╔══██╗ ██╔══██╗╚██╗ ██╔╝", (255, 105, 180), (255, 215, 0))}
  {gradient_text("  ██████╔╝██║██████╔╝   ██║   ███████║██║  ██║ ███████║ ╚████╔╝ ", (255, 215, 0), (57, 255, 20))}
  {gradient_text("  ██╔══██╗██║██╔══██╗   ██║   ██╔══██║██║  ██║ ██╔══██║  ╚██╔╝  ", (0, 255, 255), (186, 85, 211))}
  {gradient_text("  ██████╔╝██║██║  ██║   ██║   ██║  ██║██████╔╝ ██║  ██║   ██║   ", (186, 85, 211), (255, 20, 147))}
"""
    print(banner)
    typewriter(f"  SYSTEM SCAN FOR SUBJECT: [ {Color.GOLD}{TARGET_NAME}{Color.CYAN} ]", 0.02, Color.CYAN)
    print("  " + gradient_text("="*64, (255, 20, 147), (0, 255, 255)) + "\n")
    sleep(0.4)

    # Progress bars
    animated_progress_bar("Scanning memories...", duration=1.8)
    animated_progress_bar("Checking friendship status...", duration=1.6)
    animated_progress_bar("Verifying birthday...", duration=2.0)
    
    print("\n  " + Color.BOLD + Color.WHITE + "[ SCAN RESULTS & SYSTEM VERDICTS ]" + Color.RESET)
    print("  " + "-"*52)
    sleep(0.4)

    verdicts = [
        ("[OK] Kindness detected", "OVERFLOW_ERROR (Pure Gold Heart)"),
        ("[OK] Smile level", "100% [MAXIMUM RADIANCE]"),
        ("[OK] Best Friend", "Verified (Lifetime VIP Clearance)"),
        ("[OK] Happiness Module", "Activated [PERMANENT MODE]"),
        ("[OK] Positive Energy", "100,000 Megawatts Detected")
    ]

    for label, status in verdicts:
        sys.stdout.write(f"  {Color.BRIGHT_GREEN}{label.ljust(28)}{Color.RESET} -> {Color.GOLD}{status}{Color.RESET}\n")
        sys.stdout.flush()
        sleep(0.4)

    print("\n  " + gradient_text(f">> ALL VERIFICATIONS PASSED! UNLOCKING SPECIAL CELEBRATION...", (0, 255, 255), (255, 215, 0)))
    sleep(2.0)

# =============================================================================
# SCENE 3: INTERACTIVE CANDLE CEREMONY & CAKE
# =============================================================================
def scene_3_cake_ceremony():
    firework_burst()
    clear_screen()
    
    print("\n")
    
    def render_cake(lit=True):
        flames = f"{Color.GOLD}  *     *     *     *     *     *     *     *     *{Color.RESET}" if lit else f"{Color.SOFT_GRAY}  ( ~ ) ( ~ ) ( ~ ) ( ~ ) ( ~ ) ( ~ ) ( ~ ) ( ~ ) ( ~ ){Color.RESET}"
        candles= f"{Color.NEON_PINK}  |     |     |     |     |     |     |     |     |{Color.RESET}"
        
        cake = [
            flames,
            candles,
            gradient_text(" +-------------------------------------------------+", (255, 105, 180), (255, 215, 0)),
            gradient_text(" |       H A P P Y    B I R T H D A Y !       |", (255, 215, 0), (0, 255, 255)),
            gradient_text("+---------------------------------------------------+", (0, 255, 255), (186, 85, 211)),
            gradient_text(f"| ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |", (186, 85, 211), (255, 20, 147)),
            gradient_text("+-----------------------------------------------------+", (255, 20, 147), (255, 215, 0)),
            gradient_text(f"|  *   *   *   {TARGET_NAME.center(21)}   *   *   *  |", (255, 215, 0), (57, 255, 20)),
            gradient_text("| ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ |", (57, 255, 20), (0, 255, 255)),
            gradient_text("+-----------------------------------------------------+", (0, 255, 255), (255, 105, 180))
        ]
        
        for line in cake:
            print("        " + line)

    render_cake(lit=True)
    print("\n")
    
    # Interactive Candle Blow-Out Prompt
    typewriter("  Make a wish, CHANDANA! Press [ENTER] to blow out the candles... ", 0.03, Color.GOLD, new_line=False)
    try:
        input()
    except Exception:
        sleep(2.0)
        
    clear_screen()
    print("\n")
    render_cake(lit=False)
    print("\n")
    typewriter("  *WHOOSH!* The candles are blown out! May all your wishes come true! ", 0.03, Color.MINT)
    sleep(1.5)

# =============================================================================
# SCENE 4: HEARTFELT MESSAGE CARD & GRAND FINALE
# =============================================================================
def scene_4_final_card():
    clear_screen()
    print("\n")
    
    box_width = 72
    top_border    = gradient_text("+" + "-"*(box_width-2) + "+", (255, 20, 147), (0, 255, 255))
    header_border = gradient_text("+" + "-"*(box_width-2) + "+", (0, 255, 255), (255, 215, 0))
    bottom_border = gradient_text("+" + "-"*(box_width-2) + "+", (255, 215, 0), (255, 20, 147))

    print("  " + top_border)
    title_text = f"SPECIAL BIRTHDAY MESSAGE FOR {TARGET_NAME}"
    print(f"  {Color.NEON_PINK}|{Color.RESET} {Color.BOLD}{Color.GOLD}{title_text.center(box_width-4)}{Color.RESET} {Color.CYAN}|{Color.RESET}")
    print("  " + header_border)

    message_lines = [
        "",
        f"Happy Birthday, {TARGET_NAME}!",
        "",
        "Thank you for being such an amazing friend.",
        "I hope this year brings you happiness, success,",
        "good health, and countless beautiful memories.",
        "",
        "Never stop smiling.",
        "Have an unforgettable birthday!",
        ""
    ]

    for line in message_lines:
        padded = line.center(box_width - 4)
        sys.stdout.write(f"  {Color.NEON_PINK}|{Color.RESET} {Color.WHITE}{Color.BOLD}")
        for char in padded:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.012 * SPEED)
        sys.stdout.write(f"{Color.RESET} {Color.CYAN}|{Color.RESET}\n")
        sleep(0.08)

    print("  " + bottom_border)
    print("\n")
    sleep(0.5)

    # Optional Audio Playback
    if HAS_SOUND and PLAY_AUDIO:
        print(gradient_text("  playing Happy Birthday Tune...", (255, 215, 0), (255, 105, 180)))
        play_happy_birthday_tune()

    # Confetti Burst
    confetti_symbols = ["*", "+", "@", "#", "$", "%", "&", "!", "o", "O"]
    print("\n  " + gradient_text("* "*32, (255, 20, 147), (255, 215, 0)))
    
    for _ in range(5):
        confetti_line = "  " + "".join(
            random.choice(confetti_symbols) + "   " if random.random() < 0.4 else "    " 
            for _ in range(16)
        )
        print(confetti_line)
        time.sleep(0.12 * SPEED)
        
    print("\n")
    banner_text = " SYSTEM STATUS: FRIENDSHIP FOREVER <3 "
    print("  " + gradient_text("="*68, (255, 20, 147), (0, 255, 255)))
    print("  " + banner_text.center(68))
    print("  " + gradient_text("="*68, (0, 255, 255), (255, 215, 0)) + "\n\n")

    typewriter(f"  [SESSION COMPLETE] Have the most wonderful birthday, {TARGET_NAME}!\n", 0.02, Color.MINT)

# =============================================================================
# MAIN EXECUTION ENTRY POINT
# =============================================================================
def main():
    try:
        scene_1_boot()
        scene_2_diagnostics()
        scene_3_cake_ceremony()
        scene_4_final_card()
    except KeyboardInterrupt:
        print(f"\n\n{Color.GOLD}[!] Sequence paused. Happy Birthday, {TARGET_NAME}! <3{Color.RESET}\n")
        sys.exit(0)

if __name__ == "__main__":
    main()
