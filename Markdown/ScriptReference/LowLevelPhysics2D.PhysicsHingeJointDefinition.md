---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsHingeJointDefinition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsHingeJointDefinition.html"
source_sha256: ddf8cb8f95b844fe0c5fc2e64b31e46003eacc0c45d97bdbdde67ba1e2cf65a8
---

# PhysicsHingeJointDefinition

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A joint definition used to specify properties when creating a [PhysicsHingeJoint](LowLevelPhysics2D.PhysicsHingeJoint.md).

### Static Properties

| Property | Description |
| --- | --- |
| [defaultDefinition](LowLevelPhysics2D.PhysicsHingeJointDefinition-defaultDefinition.md) | Create a default PhysicsHingeJoint definition. |

### Properties

| Property | Description |
| --- | --- |
| [bodyA](LowLevelPhysics2D.PhysicsHingeJointDefinition-bodyA.md) | The first body the joint constrains. |
| [bodyB](LowLevelPhysics2D.PhysicsHingeJointDefinition-bodyB.md) | The second body the joint constrains. |
| [collideConnected](LowLevelPhysics2D.PhysicsHingeJointDefinition-collideConnected.md) | Whether the shapes on the pair of bodies can come into contact. |
| [drawScale](LowLevelPhysics2D.PhysicsHingeJointDefinition-drawScale.md) | Controls the scaling of the joint drawing. Not all joints have scalable elements but those that do will use this scaling. |
| [enableLimit](LowLevelPhysics2D.PhysicsHingeJointDefinition-enableLimit.md) | Enable/disable the joint angle limit. |
| [enableMotor](LowLevelPhysics2D.PhysicsHingeJointDefinition-enableMotor.md) | Enable/disable the joint motor. |
| [enableSpring](LowLevelPhysics2D.PhysicsHingeJointDefinition-enableSpring.md) | Enable/Disable the rotational spring. |
| [enableUnpinned](LowLevelPhysics2D.PhysicsHingeJointDefinition-enableUnpinned.md) | Enable/Disable unpinned mode where only Body A is affected and body B and its local anchor point is ignored. Body B must still be assigned so it is typical to assign a static ground body, preferably shared/reused. |
| [forceThreshold](LowLevelPhysics2D.PhysicsHingeJointDefinition-forceThreshold.md) | The force threshold beyond which a joint event will be produced. |
| [localAnchorA](LowLevelPhysics2D.PhysicsHingeJointDefinition-localAnchorA.md) | The local anchor frame constraint relative to bodyA's origin. |
| [localAnchorB](LowLevelPhysics2D.PhysicsHingeJointDefinition-localAnchorB.md) | The local anchor frame constraint relative to bodyB's origin. |
| [lowerAngleLimit](LowLevelPhysics2D.PhysicsHingeJointDefinition-lowerAngleLimit.md) | The lower angle limit, in degrees. |
| [maxMotorTorque](LowLevelPhysics2D.PhysicsHingeJointDefinition-maxMotorTorque.md) | The maximum torque the motor can apply, usually in newton-meters. |
| [motorSpeed](LowLevelPhysics2D.PhysicsHingeJointDefinition-motorSpeed.md) | The desired motor speed, usually in degrees per second. |
| [springDamping](LowLevelPhysics2D.PhysicsHingeJointDefinition-springDamping.md) | The spring damping, non-dimensional. Use 1 for critical damping. |
| [springFrequency](LowLevelPhysics2D.PhysicsHingeJointDefinition-springFrequency.md) | The spring stiffness frequency, in cycles per second. |
| [springTargetAngle](LowLevelPhysics2D.PhysicsHingeJointDefinition-springTargetAngle.md) | The spring target angle, in degrees. |
| [torqueThreshold](LowLevelPhysics2D.PhysicsHingeJointDefinition-torqueThreshold.md) | The torque threshold beyond which a joint event will be produced. |
| [tuningDamping](LowLevelPhysics2D.PhysicsHingeJointDefinition-tuningDamping.md) | Controls the joint stiffness damping, non-dimensional. Use 1 for critical damping. |
| [tuningFrequency](LowLevelPhysics2D.PhysicsHingeJointDefinition-tuningFrequency.md) | Controls the joint stiffness frequency, in cycles per second. |
| [upperAngleLimit](LowLevelPhysics2D.PhysicsHingeJointDefinition-upperAngleLimit.md) | The upper angle limit, in degrees. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsHingeJointDefinition](LowLevelPhysics2D.PhysicsHingeJointDefinition-ctor.md) | Create a default PhysicsHingeJoint definition. |
