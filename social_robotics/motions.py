"""Keyframe animations for the robot.

Each motion lists the joints it uses, then one row per keyframe:
``(time in ms, angle in radians for each joint)``.
"""

# Joint names as the robot knows them
LEFT_ARM_LOWER_ROLL = "body.arms.left.lower.roll"
LEFT_ARM_UPPER_PITCH = "body.arms.left.upper.pitch"
RIGHT_ARM_LOWER_ROLL = "body.arms.right.lower.roll"
RIGHT_ARM_UPPER_PITCH = "body.arms.right.upper.pitch"
HEAD_PITCH = "body.head.pitch"
HEAD_YAW = "body.head.yaw"
LEFT_LEG_UPPER_PITCH = "body.legs.left.upper.pitch"
RIGHT_LEG_FOOT_ROLL = "body.legs.right.foot.roll"
RIGHT_LEG_LOWER_PITCH = "body.legs.right.lower.pitch"
RIGHT_LEG_UPPER_PITCH = "body.legs.right.upper.pitch"
RIGHT_LEG_UPPER_YAW = "body.legs.right.upper.yaw"
TORSO_YAW = "body.torso.yaw"


def _motion(joints, *rows):
    """Expand compact rows into the frame format of ``rom.actuator.motor.write``."""
    return [
        {"time": time, "data": dict(zip(joints, angles, strict=True))}
        for time, *angles in rows
    ]


# --- Emotions ---

RAGE = _motion(
    (
        HEAD_PITCH,
        HEAD_YAW,
        RIGHT_ARM_UPPER_PITCH,
        RIGHT_ARM_LOWER_ROLL,
        LEFT_ARM_UPPER_PITCH,
        LEFT_ARM_LOWER_ROLL,
        TORSO_YAW,
    ),
    (0, 0.1, 0, -2.2, -1, -2.0, -1, -0.8),
    (300, 0.15, 0, -2.0, -1, -2.0, -1, 0.8),
    (600, 0.175, 0.872, -2.2, -1, -2.0, -1, -0.8),
    (900, 0.175, -0.872, -2.0, -1, -2.0, -1, 0.8),
    (1200, 0.175, 0.872, -2.2, -1, -2.0, -1, -0.8),
    (1500, 0.175, -0.872, -2.0, -1, -2.0, -1, 0.8),
    (1800, 0.175, 0.872, -2.2, -1, -2.0, -1, -0.8),
    (2100, 0.175, -0.872, -2.0, -1, -2.0, -1, 0.8),
    (2400, 0.175, 0.872, -2.2, -1, -2.0, -1, -0.8),
    (2700, 0.175, -0.872, -2.0, -1, -2.0, -1, 0.8),
    (3000, 0.175, 0.872, -2.2, -1, -2.0, -1, -0.8),
    (3300, 0.175, -0.872, -2.0, -1, -2.0, -1, 0.8),
    (3600, 0.175, 0.872, -2.2, -1, -2.0, -1, -0.8),
)

ANGER = _motion(
    (
        HEAD_PITCH,
        HEAD_YAW,
        RIGHT_ARM_UPPER_PITCH,
        RIGHT_ARM_LOWER_ROLL,
        LEFT_ARM_UPPER_PITCH,
        LEFT_ARM_LOWER_ROLL,
    ),
    (0, 0.1, 0, -2.0, -1, -2.0, -1),
    (400, 0.15, 0, -2.0, -1, -2.0, -1),
    (800, 0.175, 0.872, -2.0, -1, -2.0, -1),
    (1200, 0.175, -0.872, -2.0, -1, -2.0, -1),
    (1600, 0.175, 0.872, -2.0, -1, -2.0, -1),
    (2000, 0.175, -0.872, -2.0, -1, -2.0, -1),
    (2400, 0.175, 0.872, -2.0, -1, -2.0, -1),
    (2800, 0.175, -0.872, -2.0, -1, -2.0, -1),
    (3200, 0.175, -0.872, -2.0, -1, -2.0, -1),
)

ANNOYANCE = _motion(
    (
        HEAD_PITCH,
        HEAD_YAW,
        RIGHT_ARM_UPPER_PITCH,
        TORSO_YAW,
    ),
    (0, 0.1, 0, -1.0, 0.2),
    (400, 0.15, -0.5, -1.5, 0.4),
    (800, 0.175, -0.7, -1.75, 0.5),
    (1200, 0.175, -0.872, -2.0, 0.8),
    (1600, 0.175, -0.872, -2.0, 0.8),
    (2000, 0.175, -0.872, -2.0, 0.8),
    (2400, 0.175, -0.872, -2.0, 0.8),
    (2800, 0.175, -0.872, -2.0, 0.8),
    (3200, 0.175, -0.872, -2.0, 0.8),
)

APPREHENSION = _motion(
    (
        HEAD_PITCH,
        HEAD_YAW,
        RIGHT_ARM_UPPER_PITCH,
        RIGHT_ARM_LOWER_ROLL,
        LEFT_ARM_UPPER_PITCH,
        LEFT_ARM_LOWER_ROLL,
    ),
    (0, 0.1, 0, 0, -1, -2.0, -1),
    (400, 0.15, 0, -1.4, -1, -2.0, -1),
    (800, 0.175, 0.5, -1.4, -1, -2.0, -1),
    (1200, 0.175, 0.5, -1.4, -1, -2.0, -1),
    (1600, 0.175, 0.5, -1.4, -1, -2.0, -1),
    (2000, 0.175, 0.5, -1.4, -1, -2.0, -1),
    (2400, 0.175, 0.5, -1.4, -1, -2.0, -1),
    (2800, 0.175, 0.5, -1.4, -1, -2.0, -1),
    (3200, 0.175, 0.5, -1.4, -1, -2.0, -1),
)

FEAR = _motion(
    (
        HEAD_PITCH,
        HEAD_YAW,
        RIGHT_ARM_UPPER_PITCH,
        RIGHT_ARM_LOWER_ROLL,
        LEFT_ARM_UPPER_PITCH,
        LEFT_ARM_LOWER_ROLL,
        TORSO_YAW,
    ),
    (0, 0.1, 0, 0, -1, -2.0, -1, 0.8),
    (400, 0.15, 0, -1.4, -1, -2.0, -1, 0.8),
    (800, 0.175, 0.5, -1.4, -1, -2.0, -1, 0.8),
    (1200, 0.175, 0.5, -1.4, -1, -2.0, -1, 0.8),
    (1600, 0.175, 0.5, -1.4, -1, -2.0, -1, 0.8),
    (2000, 0.175, 0.5, -1.4, -1, -2.0, -1, 0.8),
    (2400, 0.175, 0.5, -1.4, -1, -2.0, -1, 0.8),
    (2800, 0.175, 0.5, -1.4, -1, -2.0, -1, 0.8),
    (3200, 0.175, 0.5, -1.4, -1, -2.0, -1, 0.8),
)

ECSTASY = _motion(
    (
        RIGHT_ARM_UPPER_PITCH,
        RIGHT_ARM_LOWER_ROLL,
        LEFT_ARM_UPPER_PITCH,
        LEFT_ARM_LOWER_ROLL,
        HEAD_PITCH,
        HEAD_YAW,
    ),
    (0, -2.5, 1.0, -2.3, 1.0, 0.175, 0),
    (300, -2.5, 0.5, -2.3, 0.5, -0.175, 0.2),
    (600, -2.5, -0.5, -2.3, -0.5, 0.175, -0.2),
    (900, -2.5, 0.5, -2.3, 0.5, -0.175, 0.2),
    (1200, -2.5, -0.5, -2.3, -0.5, 0.175, -0.2),
    (1500, -2.5, 0.5, -2.3, 0.5, -0.175, 0.2),
    (1800, -2.5, -0.5, -2.3, -0.5, 0.175, -0.2),
    (2100, -2.5, 0.5, -2.3, 0.5, -0.175, 0.2),
    (2400, -2.5, -0.5, -2.3, -0.5, 0.175, -0.2),
    (2700, -2.5, 0.5, -2.3, 0.5, -0.175, 0.2),
    (3000, -2.5, -0.5, -2.3, -0.5, 0.175, 0),
    (3300, -2.5, 0.5, -2.3, 0.5, 0.175, 0),
)

JOY = _motion(
    (
        RIGHT_ARM_UPPER_PITCH,
        RIGHT_ARM_LOWER_ROLL,
        LEFT_ARM_UPPER_PITCH,
        LEFT_ARM_LOWER_ROLL,
    ),
    (0, -2.5, 1.0, -2.3, 1.0),
    (400, -2.5, 0.5, -2.3, 0.5),
    (800, -2.5, -0.5, -2.3, -0.5),
    (1200, -2.5, 0.5, -2.3, 0.5),
    (1600, -2.5, -0.5, -2.3, -0.5),
    (2000, -2.5, 0.5, -2.3, 0.5),
    (2400, -2.5, -0.5, -2.3, -0.5),
    (2800, -2.5, 0.5, -2.3, 0.5),
)

SERENITY = _motion(
    (
        RIGHT_ARM_UPPER_PITCH,
        LEFT_ARM_UPPER_PITCH,
        HEAD_PITCH,
    ),
    (0, -2.5, -2.3, -0.175),
)

PENSIVENESS = _motion(
    (
        HEAD_PITCH,
        HEAD_YAW,
        RIGHT_ARM_UPPER_PITCH,
        LEFT_ARM_UPPER_PITCH,
    ),
    (0, 0.1, 0, 0.5, 0.5),
    (2000, 0.15, 0, 0.05, 0.05),
    (2200, 0.175, 0.5, 0.05, 0.05),
    (4200, 0.175, -0.5, 0.05, 0.05),
    (6200, 0.175, 0.5, 0.05, 0.05),
    (8200, 0.175, -0.5, 0.05, 0.05),
    (10200, 0.175, 0.5, 0.05, 0.05),
    (12200, 0.175, -0.5, 0.05, 0.05),
)

SADNESS = _motion(
    (
        HEAD_PITCH,
        HEAD_YAW,
        RIGHT_ARM_UPPER_PITCH,
        LEFT_ARM_UPPER_PITCH,
        LEFT_LEG_UPPER_PITCH,
        RIGHT_LEG_UPPER_PITCH,
    ),
    (0, 0.1, 0, 0.5, 0.5, 0, 0),
    (2000, 0.15, 0, 0.4, 0.4, -0.05, -0.05),
    (2200, 0.175, 0.5, 0.3, 0.3, -0.1, -0.1),
    (4200, 0.175, -0.5, 0.2, 0.2, -0.15, -0.15),
    (6200, 0.175, 0.5, 0.2, 0.2, -0.2, -0.2),
    (8200, 0.175, -0.5, 0.2, 0.2, -0.2, -0.2),
    (10200, 0.175, 0.5, 0.2, 0.2, -0.2, -0.2),
    (12200, 0.175, -0.5, 0.2, 0.2, -0.2, -0.2),
)

GRIEF = _motion(
    (
        HEAD_PITCH,
        HEAD_YAW,
        RIGHT_ARM_UPPER_PITCH,
        LEFT_ARM_UPPER_PITCH,
        LEFT_LEG_UPPER_PITCH,
        RIGHT_LEG_UPPER_PITCH,
    ),
    (0, 0.1, 0, 0.5, 0.5, 0, 0),
    (2000, 0.15, 0, 0.4, 0.4, -0.05, -0.05),
    (2200, 0.175, 0.5, 0.3, 0.3, -0.1, -0.1),
    (4200, 0.175, -0.5, 0.2, 0.2, -0.2, -0.2),
    (6200, 0.175, 0.5, 0.2, 0.2, -0.3, -0.3),
    (8200, 0.175, -0.5, 0.2, 0.2, -0.4, -0.4),
    (10200, 0.175, 0.5, 0.2, 0.2, -0.5, -0.5),
    (12200, 0.175, -0.5, 0.2, 0.2, -0.5, -0.5),
)

# --- Gestures and stepping backwards ---

SHAKE_HEAD = _motion(
    (HEAD_YAW,),
    (400, -0.1),
    (800, 0.1),
    (1200, -0.1),
    (1600, 0.0),
)

NOD = _motion(
    (HEAD_PITCH,),
    (400, 0.1),
    (1200, -0.1),
    (2000, 0.1),
    (2400, 0.0),
)

SHIFT_WEIGHT_LEFT = _motion(
    (
        RIGHT_LEG_UPPER_PITCH,
        LEFT_LEG_UPPER_PITCH,
    ),
    (0, -0.15, 0.15),
)

LIFT_RIGHT_LEG = _motion(
    (
        RIGHT_LEG_UPPER_PITCH,
        RIGHT_LEG_LOWER_PITCH,
    ),
    (0, -0.28, 0.28),
)

HANDS_UP = _motion(
    (
        LEFT_ARM_UPPER_PITCH,
        RIGHT_ARM_UPPER_PITCH,
    ),
    (0, 0.0, 0.0),
    (400, -2.5, -2.5),
    (800, -2.5, -2.5),
)

SWING_RIGHT_LEG_BACK = _motion(
    (RIGHT_LEG_UPPER_YAW,),
    (0, -0.1),
    (1000, -0.2),
    (2000, -0.3),
    (3000, -0.4),
    (4000, -0.5),
)

LOWER_RIGHT_LEG = _motion(
    (
        RIGHT_LEG_UPPER_PITCH,
        RIGHT_LEG_LOWER_PITCH,
        RIGHT_LEG_UPPER_YAW,
    ),
    (0, 0.0, 0.0, -0.2),
)

LEVEL_RIGHT_FOOT = _motion(
    (RIGHT_LEG_FOOT_ROLL,),
    (0, -0.05),
    (1000, 0.0),
)

SHIFT_WEIGHT_CENTER = _motion(
    (
        RIGHT_LEG_UPPER_PITCH,
        LEFT_LEG_UPPER_PITCH,
    ),
    (0, 0.1, -0.1),
)
