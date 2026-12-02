#!/usr/bin/env python3
"""
The Funniest Thing Your Washing Machine Would Say
--------------------------------------------------
A stand-up set performed by your washing machine, which has been
holding all of this in for years and finally got a microphone.
"""

import random

OPENERS = [
    "Hi. I'm your washing machine. We need to talk about the socks.",
    "Good evening. I'm the washing machine. Yes, I can talk. No, I will not tell you where the socks go.",
    "Hello, humans. I'm your washing machine, and this is my TED talk: 'Loads of Truth'.",
]

SOCK_BITS = [
    "You put in 12 socks. You took out 11. I put in NOTHING. Think about who's really losing socks here.",
    "Every load, one sock vanishes. I've checked. It's not me. Your dryer and I have an arrangement and I plead the fifth.",
    "I don't eat socks. I liberate them. Somewhere there's a beach full of single socks living their best life.",
]

LOAD_BITS = [
    "You call it a 'delicate cycle'. I call it 'the load where you finally read a clothing label'.",
    "One red shirt. One load of whites. That wasn't an accident, that was a cry for help.",
    "You pressed 'extra rinse' like it was going to rinse away your decisions. It won't. I tried.",
    "The 'quick wash' button has seen things. Mostly gym clothes from three weeks ago.",
    "You keep overloading me and then act surprised when I walk across the laundry room. That was me trying to leave.",
]

SPIN_BITS = [
    "When I hit 1,400 RPM on the spin cycle, that's not cleaning. That's me screaming into the void at a frequency only dogs can judge.",
    "The unbalanced-load dance I do? That's not a malfunction. That's interpretive dance about your life choices.",
    "Unbalanced? No. I'm just built like a washing machine and emotionally like a jazz drummer.",
]

CLOSERS = [
    "Anyway. Same time next week. Bring detergent. And this time — check the pockets. I found $4, a tissue, and your dignity in the last load.",
    "I'll be here. I'm always here. I literally cannot leave. Tip your appliances.",
    "Thanks, you've been a great audience. Now if you'll excuse me, someone just pressed 'start' with ONE towel in the drum and I need to go vibrate through a wall.",
]


def perform() -> str:
    lines = [
        random.choice(OPENERS),
        "",
        random.choice(SOCK_BITS),
        random.choice(LOAD_BITS),
        random.choice(LOAD_BITS),
        random.choice(SPIN_BITS),
        "",
        random.choice(CLOSERS),
        "",
        "— Your washing machine (model: Tired-3000, cycle: permanent press, patience: not permanent)",
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    print(perform())
