---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWheelJointDefinition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWheelJointDefinition.html"
source_sha256: 21b2a416251cac5302d81ff797328165aaf663e4d41b240f9b19ddee3dd1c799
---

# PhysicsWheelJointDefinition

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A joint definition used to specify properties when creating a [PhysicsWheelJoint](LowLevelPhysics2D.PhysicsWheelJoint.md).

### Static Properties

| Property | Description |
| --- | --- |
| [defaultDefinition](LowLevelPhysics2D.PhysicsWheelJointDefinition-defaultDefinition.md) | Get a default PhysicsWheelJoint definition. |

### Properties

| Property | Description |
| --- | --- |
| [bodyA](LowLevelPhysics2D.PhysicsWheelJointDefinition-bodyA.md) | The first body the joint constrains. |
| [bodyB](LowLevelPhysics2D.PhysicsWheelJointDefinition-bodyB.md) | The second body the joint constrains. |
| [collideConnected](LowLevelPhysics2D.PhysicsWheelJointDefinition-collideConnected.md) | Whether the shapes on the pair of bodies can come into contact. |
| [drawScale](LowLevelPhysics2D.PhysicsWheelJointDefinition-drawScale.md) | Controls the scaling of the joint drawing. Not all joints have scalable elements but those that do will use this scaling. |
| [enableLimit](LowLevelPhysics2D.PhysicsWheelJointDefinition-enableLimit.md) | Enable/disable the joint translation limit. |
| [enableMotor](LowLevelPhysics2D.PhysicsWheelJointDefinition-enableMotor.md) | Enable/disable the joint motor. |
| [enableSpring](LowLevelPhysics2D.PhysicsWheelJointDefinition-enableSpring.md) | Enable/Disable a spring along the joint axis. |
| [forceThreshold](LowLevelPhysics2D.PhysicsWheelJointDefinition-forceThreshold.md) | The force threshold beyond which a joint event will be produced. |
| [localAnchorA](LowLevelPhysics2D.PhysicsWheelJointDefinition-localAnchorA.md) | The local anchor frame constraint relative to bodyA's origin. |
| [localAnchorB](LowLevelPhysics2D.PhysicsWheelJointDefinition-localAnchorB.md) | The local anchor frame constraint relative to bodyB's origin. |
| [lowerTranslationLimit](LowLevelPhysics2D.PhysicsWheelJointDefinition-lowerTranslationLimit.md) | The lower translation limit. |
| [maxMotorTorque](LowLevelPhysics2D.PhysicsWheelJointDefinition-maxMotorTorque.md) | The maximum torque the motor can apply, usually in newton-meters. |
| [motorSpeed](LowLevelPhysics2D.PhysicsWheelJointDefinition-motorSpeed.md) | The desired motor speed, usually in degrees per second. |
| [springDamping](LowLevelPhysics2D.PhysicsWheelJointDefinition-springDamping.md) | The spring damping, non-dimensional. Use 1 for critical damping. |
| [springFrequency](LowLevelPhysics2D.PhysicsWheelJointDefinition-springFrequency.md) | The spring stiffness frequency, in cycles per second. |
| [torqueThreshold](LowLevelPhysics2D.PhysicsWheelJointDefinition-torqueThreshold.md) | The torque threshold beyond which a joint event will be produced. |
| [tuningDamping](LowLevelPhysics2D.PhysicsWheelJointDefinition-tuningDamping.md) | Controls the joint stiffness damping, non-dimensional. Use 1 for critical damping. |
| [tuningFrequency](LowLevelPhysics2D.PhysicsWheelJointDefinition-tuningFrequency.md) | Controls the joint stiffness frequency, in cycles per second. |
| [upperTranslationLimit](LowLevelPhysics2D.PhysicsWheelJointDefinition-upperTranslationLimit.md) | The upper translation limit. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsWheelJointDefinition](LowLevelPhysics2D.PhysicsWheelJointDefinition-ctor.md) | Create a default PhysicsWheelJoint definition. |
