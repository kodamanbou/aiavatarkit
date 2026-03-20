"""Minimal VRChat companion mode example.

This sample attaches AIAvatarKit to the master's VRChat client:
- audio output is routed to the master's VRChat microphone path
- visual control is sent only through Avatar OSC

Update the device indices and API key before running.
"""

import asyncio

from aiavatar import AIAvatar
from aiavatar.animation.vrchat import VRChatAnimationController
from aiavatar.face.vrchat import VRChatFaceController

OPENAI_API_KEY = "YOUR_OPENAI_API_KEY"
MASTER_VRCHAT_MIC_DEVICE_INDEX = 13

SYSTEM_PROMPT = """
# Avatar control
- You can use face tags: joy, angry, sorrow, fun, surprise.
- You can use animation tags: angry_hands_on_waist, concern_right_hand_front, waving_arm, nodding_once.
- Insert tags like [face:joy] or [animation:waving_arm] when useful.
"""

aiavatar_app = AIAvatar(
    openai_api_key=OPENAI_API_KEY,
    input_device_index=-1,  # Use the OS default microphone or upstream input source
    output_device_index=MASTER_VRCHAT_MIC_DEVICE_INDEX,
    face_controller=VRChatFaceController(
        # Sends integer values to /avatar/parameters/FaceOSC by default
        faces={
            "neutral": 0,
            "joy": 1,
            "angry": 2,
            "sorrow": 3,
            "fun": 4,
            "surprise": 5,
        },
    ),
    animation_controller=VRChatAnimationController(
        # Sends integer values to /avatar/parameters/VRCEmote by default
        animations={
            "idling": 0,
            "angry_hands_on_waist": 1,
            "concern_right_hand_front": 2,
            "waving_arm": 3,
            "nodding_once": 4,
        },
    ),
    system_prompt=SYSTEM_PROMPT,
    debug=True,
)


if __name__ == "__main__":
    asyncio.run(aiavatar_app.start_listening())
