import sys
import io
import os
import time
import random
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

from rich.console import Console
from rich.text import Text
from rich.panel import Panel
from rich.align import Align
from rich.style import Style
from rich.rule import Rule

# ──────────────────────────────────────────
#  AUDIO SETUP
# ──────────────────────────────────────────
MUSIC_FILE = Path(__file__).parent / "202605312108.mp3"

try:
    import pygame
    pygame.mixer.pre_init(frequency=44100, size=-16, channels=2, buffer=512)  # 49392 = 44100 * 1.12 → musik 12% lebih cepat
    pygame.mixer.init()
    AUDIO_AVAILABLE = True
except Exception:
    AUDIO_AVAILABLE = False

def play_music():
    """Mulai play musik di background."""
    if not AUDIO_AVAILABLE:
        return
    try:
        pygame.mixer.music.load(str(MUSIC_FILE))
        pygame.mixer.music.set_volume(0.55)
        pygame.mixer.music.play()
    except Exception as e:
        pass  # Lanjut tanpa musik jika gagal

def stop_music():
    """Stop musik."""
    if not AUDIO_AVAILABLE:
        return
    try:
        pygame.mixer.music.fadeout(1000)  # Fade out 2 detik
    except Exception:
        pass

console = Console()

# ──────────────────────────────────────────
#  COLOR PALETTE
# ──────────────────────────────────────────
C_TITLE    = "bold bright_magenta"
C_ARTIST   = "dim magenta"
C_VERSE    = "pale_violet_red1 italic"
C_CHORUS   = "bold white"
C_ADDED    = "bold bright_magenta italic"
C_HEART    = "bold red"
C_DIM      = "dim white"
C_DIVIDER  = "magenta"

LYRICS = [
    # Bridge
    ("bridge", "'Cause there is something and there is nothing",    C_VERSE,  0.8),
    ("bridge", "There is nothing in-between",                       C_VERSE,  0.8,  0.10),  # ← lebih lambat
    ("bridge", "",                                                   "",       0.2),
    ("bridge", "And in my eyes, there is a tiny dancer",            C_VERSE,  0.8,  0.10),
    ("bridge", "Watching over me, he's singing",                    C_VERSE,  1.0,  0.10),
    ("bridge", "",                                                   "",       0.05),
    ("bridge", '"She\'s a, she\'s a lady, and I am just a boy"',   C_CHORUS, 0.8,  0.13),
    ("bridge", "He's singing, \"She's a, she's a lady",             C_CHORUS, 0.8,  0.09),
    ("bridge", 'And I am just a line without a hook"',              C_CHORUS, 1.3,  0.10),

    # Chorus
    ("chorus", "Oh, baby, I am a wreck when I'm without you",       C_CHORUS, 0.8,  0.10),
    ("chorus", "I need you here to stay",                           C_CHORUS, 1.0,  0.10),
    ("chorus", "Broke all my bones that day I found you",           C_CHORUS, 0.6,  0.08),
    ("chorus", "Crying at the lake",                                C_CHORUS, 0.8,  0.11),
    ("bridge", "",                                                   "",       0.01),
    ("chorus", "Oh, was it something I said to make you feel like", C_VERSE,  0.1,  0.08),
    ("chorus", "you're a burden?",                                   C_VERSE,  0.5,  0.09),
    ("chorus", "Oh, and if I could take it all back",               C_VERSE,  0.3,  0.08),
    ("bridge", "",                                                   "",       0.02),
    ("chorus", "I swear that I would pull you from the tide",       C_CHORUS, 1.5,  0.14),
]

ASCII_HEART = [
    "   ♥‿♥   ",
]

FLOATING_HEARTS = ["♥", "♡", "♥", "♡", "♥", "♡"]

def clear():
    os.system("cls" if os.name == "nt" else "clear")

_ANSI = {
    "pale_violet_red1 italic":        "\033[3;38;5;211m",
    "bold white":                     "\033[1;97m",
    "bold bright_magenta italic":     "\033[1;3;95m",
    "bold bright_magenta":            "\033[1;95m",
}
_RST = "\033[0m"

def typewriter(text: str, style: str, char_delay: float = 0.075):
    """Print text character by character."""
    t = Text()
    for char in text:
        t.append(char, style=style)
        console.print(t, end="\r", highlight=False)
        time.sleep(char_delay)
    console.print()  # newline setelah selesai

def float_hearts(duration: float = 2.0, width: int = 60):
    """Animasi hati melayang di terminal."""
    end_time = time.time() + duration
    rows = 5
    while time.time() < end_time:
        line = ""
        for _ in range(width):
            if random.random() < 0.06:
                line += random.choice(["♥", "♡", " ", " "])
            else:
                line += " "
        console.print(f"[red]{line}[/red]")
        time.sleep(0.12)
        if time.time() < end_time - 0.5:
            # move cursor up
            sys.stdout.write(f"\033[{1}A")
            sys.stdout.flush()

def show_intro():
    clear()
    console.print()

    # Floating hearts intro
    for _ in range(6):
        hearts = " ".join(
            random.choice(FLOATING_HEARTS) if random.random() > 0.4 else " "
            for _ in range(30)
        )
        console.print(Align.center(f"[red]{hearts}[/red]"))
        time.sleep(0.1)

    console.print()

    # Title panel
    title_text = Text()
    title_text.append("♥  ", style="bold red")
    title_text.append("Line Without a Hook", style=C_TITLE)
    title_text.append("  ♥", style="bold red")

    artist_text = Text("Ricky Montgomery", style=C_ARTIST, justify="center")

    panel_content = Align.center(title_text) 

    console.print(
        Align.center(
            Panel(
                Align.center(title_text),
                border_style="magenta",
                padding=(1, 6),
                subtitle="[dim magenta]Ricky Montgomery[/dim magenta]",
            )
        )
    )

    console.print()
    time.sleep(1.2)

def show_section_separator():
    """Separator tipis yang muncul halus saat section berganti."""
    console.print(
        Align.center("[dim]· · ·[/dim]")
    )

def show_lyrics():
    prev_section = None

    for entry in LYRICS:
        section, text, style, delay_after = entry[0], entry[1], entry[2], entry[3]
        custom_delay = entry[4] if len(entry) > 4 else None
        # Tampilkan separator halus saat section berganti
        if section != prev_section and text != "":
            if prev_section is not None:
                console.print()
                show_section_separator()
            prev_section = section

        if text == "":
            console.print()
            time.sleep(delay_after)
            continue

        # Indent berbeda per section
        indent = "    " if section in ("bridge", "chorus") else "    "

        # Cetak dengan typewriter — gunakan custom delay jika ada
        sys.stdout.write(indent)
        sys.stdout.flush()
        typewriter(text, style, char_delay=custom_delay if custom_delay else 0.06)
        time.sleep(delay_after)

def show_outro():
    console.print()
    console.print(Rule(style="dim magenta"))
    console.print()

    # Animasi hati akhir
    for i in range(3):
        hearts = "  ".join(["♥"] * (i + 1))
        console.print(Align.center(f"[bold red]{hearts}[/bold red]"))
        time.sleep(0.4)
    for i in range(2, -1, -1):
        hearts = "  ".join(["♥"] * (i + 1)) if i >= 0 else ""
        console.print(Align.center(f"[bold red]{hearts}[/bold red]"))
        time.sleep(0.4)

    console.print()
    console.print(
        Align.center(
            Text("\"I am just a line without a hook\"", style="italic bright_magenta")
        )
    )
    console.print()

def main():
    play_music()       # ← musik mulai tepat sebelum lirik tampil
    show_intro()
    show_lyrics()
    show_outro()
    stop_music()       # ← fade out saat outro selesai

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n\n[dim]— interrupted —[/dim]")
        sys.exit(0)
