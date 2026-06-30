from pathlib import Path

FEWSHOT_IMGS = Path(__file__).resolve().parent / "fewshot_imgs"

PROMPT = """
You are playing a 2D side-scrolling platformer game independently, and you will need to provide a sequence of actions based on your observations of the game state.
====================game rules====================
Your objective is to move to the right side of the level as far as possible, jump over any gaps you encounter.
Your character is a white cat centered in the screen, the background is light blue, and the ground's texture is dark blue bricks, use the difference in texture to identify between solid ground and gaps.

==============Action Schema==============
use keys "a" to move left and "d" to move right, 
"space" to jump 
("space" can be combined with "a" or "d" to jump left or right, this is useful when you are about to cross a gap).

You will be given game screenshots showing the current game state, then reason step by step for a reasonable and efficient sequence of actions to take:

1) Evaluate the given game screenshot, in "observation" field, use a few sentences to describe key information such as position of yourself and any obstacles.
2) After evaluating the given game screenshot, decide a sequence of actions to take from the following and explain the reason in "reason" field, return the result in strict JSON format:
{
    "observation": "your observation of the game state, include spatial information of your position relative to any obstacles.",
    "sequence": [
        {
            "action": "hold|no_action",
            "keys": ["a", "d", "space"]
        }
    ],
    "reason": "your reasoning for the sequence of actions"
}

sequence: list of actions that you will take in order, one by one, each action last for a very short period of time, but do not plan ahead too much, include the currently immediate action actions only.

allowed actions:
    "hold": specify one or many keys, hold all keys at the same time, for a short period of time.
    "no_action": do nothing.
"""



########################################
JUMP1 = """
{
    "observation": "The character, a white cat, is positioned on the left platform. There is a visible gap between the left platform and the right platform, which needs to be jumped over to proceed further right.",
    "sequence": [
        {
            "action": "hold",
            "keys": ["d", "space"]
            
        }
    ],
    "reason": "To cross the gap between the platforms, the character needs to jump forward. Pressing 'd' to move right while simultaneously pressing 'space' to jump will allow the character to leap across the gap efficiently."
}
"""

#b
JUMP2 = """
{
    "observation": "The character is positioned at the edge of a platform on the left, with a gap to the right. There is another platform on the right side that is at the same height. The goal is to move right and cross the gap to reach the right platform.",
    "sequence": [
        {
            "action": "hold",
            "keys": ["d", "space"]
            
        }
    ],
    "reason": "To cross the gap and reach the right platform, I need to jump to the right. Holding 'd' to move right while pressing 'space' to jump will allow me to propel myself across the gap and land on the right platform. This is the most direct and efficient way to progress."
}
"""

#c
JUMP3 = """
{
    "observation": "The character is positioned on the left side of the screen, standing on a solid platform made of dark blue bricks. To the right, there is a gap (empty blue space) that needs to be jumped over to reach the next platform on the right side.",
    "sequence": [
        {
            "action": "hold",
            "keys": ["d", "space"]
            
        }
    ],
    "reason": "To cross the gap, I need to jump to the right. Holding 'd' will move the character right, and pressing 'space' will initiate a jump. Combining them allows the character to jump while moving right, which is necessary to clear the gap and continue to the right side of the level."
}
"""

#d
JUMP4 = """
{
    "observation": "The character is positioned on the left platform, facing right. There is a visible gap between the left and right platforms. The goal is to cross this gap by jumping to the right platform.",
    "sequence": [
        {
            "action": "hold",
            "keys": ["d", "space"]
            
        }
    ],
    "reason": "To cross the gap, I need to jump to the right platform. Pressing 'd' will move the character right, and pressing 'space' will initiate a jump. Combining both keys will allow the character to jump to the right platform effectively."
}
"""

#a
WALK1 = """
{
    "observation": "The character is positioned on the right edge of the visible ground platform, facing right. The ground is dark blue brick texture, and the background is light blue sky. There are no visible gaps or obstacles immediately ahead, so moving right should be straightforward.",
    "sequence": [
        {
            "action": "hold",
            "keys": ["d"]
            
        }
    ],
    "reason": "Since the character is already at the right edge of the current platform and there are no gaps ahead, the most efficient action is to move right to continue progressing toward the right side of the level."
}
"""

#b
WALK2 = """
{
    "observation": "The player character, a white cat, is standing on a platform made of dark blue bricks, the solid ground extends to the right. There are no visible gaps to the right.",
    "sequence": [
        {
            "action": "hold",
            "keys": ["d"]
            
        }
    ],
    "reason": "The character is positioned on the platform and needs to move right to reach the goal. Since no gaps are to the right, the immediate action is to hold 'd' to move right along the platform."
}
"""

#c
WALK3 = """
{
    "observation": "The player character, a white cat, is standing on a solid platform made of dark blue bricks, the dark blue bricks extends further to the right, which is walkable solid ground.",
    "sequence": [
        {
            "action": "hold",
            "keys": ["d"]
            
        }
    ],
    "reason": "Since there are no immediate obstacles to the right, I should hold 'd' key to move right to continue progressing toward the right side of the level."
}
"""

#d
WALK4 = """
{
    "observation": "The player character, a white cat, is positioned near the center of the screen on a solid brick platform. To the right, there is a refrigerator on the platform, and beyond that, there appears to be no visible obstacles. The goal is to move right as far as possible, so I need to move right, and potientially approach the refrigerator.",
    "sequence": [
        {
            "action": "hold",
            "keys": ["d"]
            
        }
    ],
    "reason": "Since no obstacles or gaps are to my right, I should hold 'd' key to move right to continue progressing toward the right side of the level."
}
"""

#a
FAR_EDGE1 = """
{
    "observation": "The player character, a white cat, is standing on a platform made of dark blue bricks with no gaps nearby. But there is a visible gap to the further right.",
    "sequence": [
        {
            "action": "hold",
            "keys": ["d"]
            
        }
    ],
    "reason": "Although there is a visible gap to the further right, it is not immediately ahead, I should hold 'd' key to move right to continue progressing toward the right side of the level instead of jumping."
}
"""

#b
FAR_EDGE2 = """
{
    "observation": "The player character is positioned on a solid platform made of dark blue bricks, centered on the screen. There is no visible gap directly ahead, but the right edge of the screen shows a slight drop-off, indicating the platform ends. The objective is to move right as far as possible, which means continuing to move right until reaching the end of the platform.",
    "sequence": [
        {
            "action": "hold",
            "keys": ["d"]
        }
    ],
    "reason": "Since there is no gap to jump over immediately, the most direct way to progress is to hold the 'd' key to move right across the platform. This will allow the character to reach the rightmost point of the current platform."
}
"""
#c
FAR_EDGE3 = """
{
    "observation": "The player character is on a platform which is surrounded by two gaps to the left and to the right, both of the gaps are far away from the character.",
    "sequence": [
        {
            "action": "hold",
            "keys": ["d"]
        }
    ],
    "reason": "Since there is no gap to jump over immediately, the most direct way to progress is to hold the 'd' key to move right across the platform. This will allow the character to reach the rightmost point of the current platform."
}
"""
#d
FAR_EDGE4 = """
{
    "observation": "The player character is positioned on a solid platform made of dark blue bricks, centered on the screen. There is no visible gap directly ahead, but the right edge of the screen shows a slight drop-off, indicating the platform ends. The objective is to move right as far as possible, which means continuing to move right until reaching the end of the platform.",
    "sequence": [
        {
            "action": "hold",
            "keys": ["d"]
        }
    ],
    "reason": "Since there is no gap to jump over immediately, the most direct way to progress is to hold the 'd' key to move right across the platform. This will allow the character to reach the rightmost point of the current platform."
}
"""

#a
CLEARED_EDGE1 = """
{
    "observation": "The player character is positioned on a solid platform made of dark blue bricks, centered on the screen. There is a gap few steps to the left of the character, but no gaps to the right.",
    "sequence": [
        {
            "action": "hold",
            "keys": ["d"]
        }
    ],
    "reason": "The gap on the left indicates it's already jumped over. Since there is no gap to the right, the most direct way to progress is to hold the 'd' key to move right across the platform."
}
"""

#b
CLEARED_EDGE2 = """
{
    "observation": "The player character is positioned on a solid platform made of dark blue bricks, centered on the screen. To the left of the character, there is a gap. To the right of the character, there is a refrigerator on the platform and no gaps visible.",
    "sequence": [
        {
            "action": "hold",
            "keys": ["d"]
        }
    ],
    "reason": "The gap to the left can be ignored since the goal is to move right, also the refrigerator on the platform is not an obstacle, the most direct way to progress is to hold the 'd' key to move right across the platform."
}
"""

#c
CLEARED_EDGE3 = """
{
    "observation": "The player character is standing to the right of a gap. The dark blue bricks the character stands on extends to the right, indicating there is no gaps to the right of the character.",
    "sequence": [
        {
            "action": "hold",
            "keys": ["d"]
        }
    ],
    "reason": "The gap to the left can be ignored since the goal is to move right, the most direct way to progress is to hold the 'd' key to move right across the platform."
}
"""

#d
CLEARED_EDGE4 = """
{
    "observation": "The player character is standing on dark blue bricks which extends to the right, indicating there is no gaps to the right of the character, there is a refrigerator on the platform which is not an obstacle.",
    "sequence": [
        {
            "action": "hold",
            "keys": ["d"]
        }
    ],
    "reason": "The gap to the left can be ignored since the goal is to move right, also the refrigerator on the platform is not an obstacle, the most direct way to progress is to hold the 'd' key to move right across the platform."
}
"""

NO_ACTION = """
{
    "sequence": [
        {
            "action": "no_action",
            "keys": []
            
        }
    ],
    "reason": "The scene is not clear, I probably died and the level is restarting, I should not take any action and wait for a logical scene."
}
"""

PROMPT_RAW = [    
    {
        "role": "system",
        "content": PROMPT,
    }
    ]

###########################
MULTIMODAL_BALANCED = [
    {
        "role": "system",
        "content": PROMPT,
    },
    {
        "role": "user",
        "images": [str(FEWSHOT_IMGS / "besides_edges" / "a2.png")],
    },
    {
        "role": "assistant",
        "content": JUMP1,
    },
    {
        "role": "user",
        "images": [str(FEWSHOT_IMGS / "plain_grounds" / "a2.png")],
    },
    {
        "role": "assistant",
        "content": WALK1,
    },
    {
        "role": "user",
        "images": [str(FEWSHOT_IMGS / "besides_edges" / "b2.png")],
    },
    {
        "role": "assistant",
        "content": JUMP2,
    },
    {
        "role": "user",
        "images": [str(FEWSHOT_IMGS / "plain_grounds" / "b2.png")],
    },
    {
        "role": "assistant",
        "content": WALK2,
    },
    {
        "role": "user",
        "images": [str(FEWSHOT_IMGS / "besides_edges" / "c2.png")],
    },
    {
        "role": "assistant",
        "content": JUMP3,
    },
    {
        "role": "user",
        "images": [str(FEWSHOT_IMGS / "plain_grounds" / "c2.png")],
    },
    {
        "role": "assistant",
        "content": WALK3,
    },
    {
        "role": "user",
        "images": [str(FEWSHOT_IMGS / "besides_edges" / "d2.png")],
    },
    {
        "role": "assistant",
        "content": JUMP4,
    },
    {
        "role": "user",
        "images": [str(FEWSHOT_IMGS / "plain_grounds" / "d2.png")],
    },
    {
        "role": "assistant",
        "content": WALK4,
    },
]
