---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsSliderJointDefinition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsSliderJointDefinition.html"
source_sha256: 88c0f3ec7d12146e1520617cd75ad66b54ca3fe2f78f4fa76b94bc4b1be7fe94
---

# PhysicsSliderJointDefinition

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A joint definition used to specify properties when creating a [PhysicsSliderJoint](LowLevelPhysics2D.PhysicsSliderJoint.md).

### Static Properties

| Property | Description |
| --- | --- |
| [defaultDefinition](LowLevelPhysics2D.PhysicsSliderJointDefinition-defaultDefinition.md) | Get a default PhysicsSliderJoint definition. |

### Properties

| Property | Description |
| --- | --- |
| [bodyA](LowLevelPhysics2D.PhysicsSliderJointDefinition-bodyA.md) | The first body the joint constrains. |
| [bodyB](LowLevelPhysics2D.PhysicsSliderJointDefinition-bodyB.md) | The second body the joint constrains. |
| [collideConnected](LowLevelPhysics2D.PhysicsSliderJointDefinition-collideConnected.md) | Whether the shapes on the pair of bodies can come into contact. |
| [drawScale](LowLevelPhysics2D.PhysicsSliderJointDefinition-drawScale.md) | Controls the scaling of the joint drawing. Not all joints have scalable elements but those that do will use this scaling. |
| [enableLimit](LowLevelPhysics2D.PhysicsSliderJointDefinition-enableLimit.md) | Enable/disable the joint translation limit. |
| [enableMotor](LowLevelPhysics2D.PhysicsSliderJointDefinition-enableMotor.md) | Enable/disable the joint motor. |
| [enableSpring](LowLevelPhysics2D.PhysicsSliderJointDefinition-enableSpring.md) | Enable/Disable a spring along the slider joint axis. |
| [forceThreshold](LowLevelPhysics2D.PhysicsSliderJointDefinition-forceThreshold.md) | The force threshold beyond which a joint event will be produced. |
| [localAnchorA](LowLevelPhysics2D.PhysicsSliderJointDefinition-localAnchorA.md) | The local anchor frame constraint relative to bodyA's origin. |
| [localAnchorB](LowLevelPhysics2D.PhysicsSliderJointDefinition-localAnchorB.md) | The local anchor frame constraint relative to bodyB's origin. |
| [lowerTranslationLimit](LowLevelPhysics2D.PhysicsSliderJointDefinition-lowerTranslationLimit.md) | The lower translation limit of this joint. This will be clamped to a lower stable limit. |
| [maxMotorForce](LowLevelPhysics2D.PhysicsSliderJointDefinition-maxMotorForce.md) | The maximum force the motor can apply, usually in newtons. |
| [motorSpeed](LowLevelPhysics2D.PhysicsSliderJointDefinition-motorSpeed.md) | The desired motor speed, usually in meters per second. |
| [springDamping](LowLevelPhysics2D.PhysicsSliderJointDefinition-springDamping.md) | The spring damping, non-dimensional. Use 1 for critical damping. |
| [springFrequency](LowLevelPhysics2D.PhysicsSliderJointDefinition-springFrequency.md) | The spring stiffness frequency, in cycles per second. |
| [springTargetTranslation](LowLevelPhysics2D.PhysicsSliderJointDefinition-springTargetTranslation.md) | The spring target translation, usually in meters. The spring-damper will drive to this translation. |
| [torqueThreshold](LowLevelPhysics2D.PhysicsSliderJointDefinition-torqueThreshold.md) | The torque threshold beyond which a joint event will be produced. |
| [tuningDamping](LowLevelPhysics2D.PhysicsSliderJointDefinition-tuningDamping.md) | Controls the joint stiffness damping, non-dimensional. Use 1 for critical damping. |
| [tuningFrequency](LowLevelPhysics2D.PhysicsSliderJointDefinition-tuningFrequency.md) | Controls the joint stiffness frequency, in cycles per second. |
| [upperTranslationLimit](LowLevelPhysics2D.PhysicsSliderJointDefinition-upperTranslationLimit.md) | The upper translation limit of this joint. Must be greater than or equal to the minimum length. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsSliderJointDefinition](LowLevelPhysics2D.PhysicsSliderJointDefinition-ctor.md) | Create a default PhysicsSliderJoint definition. |
