---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsDistanceJointDefinition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsDistanceJointDefinition.html"
source_sha256: f8d621db989927f55eb0f83102c7c115b52357fad7e0c76993e94761ed5cb30f
---

# PhysicsDistanceJointDefinition

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A joint definition used to specify properties when creating a [PhysicsDistanceJoint](LowLevelPhysics2D.PhysicsDistanceJoint.md).

### Static Properties

| Property | Description |
| --- | --- |
| [defaultDefinition](LowLevelPhysics2D.PhysicsDistanceJointDefinition-defaultDefinition.md) | Get a default PhysicsDistanceJoint definition. |

### Properties

| Property | Description |
| --- | --- |
| [bodyA](LowLevelPhysics2D.PhysicsDistanceJointDefinition-bodyA.md) | The first body the joint constrains. |
| [bodyB](LowLevelPhysics2D.PhysicsDistanceJointDefinition-bodyB.md) | The second body the joint constrains. |
| [collideConnected](LowLevelPhysics2D.PhysicsDistanceJointDefinition-collideConnected.md) | Whether the shapes on the pair of bodies can come into contact. |
| [distance](LowLevelPhysics2D.PhysicsDistanceJointDefinition-distance.md) | The desired distance constraint i.e. the rest length of this joint. This has a lower stable limit of just above zero. |
| [drawScale](LowLevelPhysics2D.PhysicsDistanceJointDefinition-drawScale.md) | Controls the scaling of the joint drawing. Not all joints have scalable elements but those that do will use this scaling. |
| [enableLimit](LowLevelPhysics2D.PhysicsDistanceJointDefinition-enableLimit.md) | Enable/disable the joint limit. |
| [enableMotor](LowLevelPhysics2D.PhysicsDistanceJointDefinition-enableMotor.md) | Enable/Disable the joint motor. |
| [enableSpring](LowLevelPhysics2D.PhysicsDistanceJointDefinition-enableSpring.md) | Enable/Disable the distance constraint to behave like a spring. If false then the distance joint will be rigid, overriding the limit and motor. |
| [forceThreshold](LowLevelPhysics2D.PhysicsDistanceJointDefinition-forceThreshold.md) | The force threshold beyond which a joint event will be produced. |
| [localAnchorA](LowLevelPhysics2D.PhysicsDistanceJointDefinition-localAnchorA.md) | The local anchor frame constraint relative to bodyA's origin. |
| [localAnchorB](LowLevelPhysics2D.PhysicsDistanceJointDefinition-localAnchorB.md) | The local anchor frame constraint relative to bodyB's origin. |
| [maxDistanceLimit](LowLevelPhysics2D.PhysicsDistanceJointDefinition-maxDistanceLimit.md) | Maximum length limit of this joint. Must be greater than or equal to the minimum length. |
| [maxMotorForce](LowLevelPhysics2D.PhysicsDistanceJointDefinition-maxMotorForce.md) | The maximum force the motor can apply, usually in newtons. |
| [minDistanceLimit](LowLevelPhysics2D.PhysicsDistanceJointDefinition-minDistanceLimit.md) | Minimum length limit of this joint. This will be clamped to a lower stable limit. |
| [motorSpeed](LowLevelPhysics2D.PhysicsDistanceJointDefinition-motorSpeed.md) | The desired motor speed, usually in meters per second. |
| [springDamping](LowLevelPhysics2D.PhysicsDistanceJointDefinition-springDamping.md) | The spring linear damping, non-dimensional. Use 1 for critical damping. |
| [springFrequency](LowLevelPhysics2D.PhysicsDistanceJointDefinition-springFrequency.md) | The spring linear stiffness frequency, in cycles per second. |
| [springLowerForce](LowLevelPhysics2D.PhysicsDistanceJointDefinition-springLowerForce.md) | The lower spring force controls how much tension the spring can sustain. |
| [springUpperForce](LowLevelPhysics2D.PhysicsDistanceJointDefinition-springUpperForce.md) | The upper spring force controls how much compression the spring can sustain. |
| [torqueThreshold](LowLevelPhysics2D.PhysicsDistanceJointDefinition-torqueThreshold.md) | The torque threshold beyond which a joint event will be produced. |
| [tuningDamping](LowLevelPhysics2D.PhysicsDistanceJointDefinition-tuningDamping.md) | Controls the joint stiffness damping, non-dimensional. Use 1 for critical damping. |
| [tuningFrequency](LowLevelPhysics2D.PhysicsDistanceJointDefinition-tuningFrequency.md) | Controls the joint stiffness frequency, in cycles per second. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsDistanceJointDefinition](LowLevelPhysics2D.PhysicsDistanceJointDefinition-ctor.md) | Create a default PhysicsDistanceJoint definition. |
