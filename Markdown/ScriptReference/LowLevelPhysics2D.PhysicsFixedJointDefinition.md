---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsFixedJointDefinition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsFixedJointDefinition.html"
source_sha256: 1bfee7f141f33608b8418edf21a30bcd8a25c26c8b70584cfc6836b5cbf79a1a
---

# PhysicsFixedJointDefinition

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A joint definition used to specify properties when creating a [PhysicsFixedJoint](LowLevelPhysics2D.PhysicsFixedJoint.md).

### Static Properties

| Property | Description |
| --- | --- |
| [defaultDefinition](LowLevelPhysics2D.PhysicsFixedJointDefinition-defaultDefinition.md) | Get a default PhysicsFixedJoint definition. |

### Properties

| Property | Description |
| --- | --- |
| [angularDamping](LowLevelPhysics2D.PhysicsFixedJointDefinition-angularDamping.md) | Angular damping, non-dimensional. Use 1 for critical damping. |
| [angularFrequency](LowLevelPhysics2D.PhysicsFixedJointDefinition-angularFrequency.md) | Angular stiffness frequency, in cycles per second. Use zero for maximum stiffness. |
| [bodyA](LowLevelPhysics2D.PhysicsFixedJointDefinition-bodyA.md) | The first body the joint constrains. |
| [bodyB](LowLevelPhysics2D.PhysicsFixedJointDefinition-bodyB.md) | The second body the joint constrains. |
| [collideConnected](LowLevelPhysics2D.PhysicsFixedJointDefinition-collideConnected.md) | Whether the shapes on the pair of bodies can come into contact. |
| [drawScale](LowLevelPhysics2D.PhysicsFixedJointDefinition-drawScale.md) | Controls the scaling of the joint drawing. Not all joints have scalable elements but those that do will use this scaling. |
| [forceThreshold](LowLevelPhysics2D.PhysicsFixedJointDefinition-forceThreshold.md) | The force threshold beyond which a joint event will be produced. |
| [linearDamping](LowLevelPhysics2D.PhysicsFixedJointDefinition-linearDamping.md) | Linear damping, non-dimensional. Use 1 for critical damping. |
| [linearFrequency](LowLevelPhysics2D.PhysicsFixedJointDefinition-linearFrequency.md) | Linear stiffness frequency, in cycles per second. Use zero for maximum stiffness. |
| [localAnchorA](LowLevelPhysics2D.PhysicsFixedJointDefinition-localAnchorA.md) | The local anchor frame constraint relative to bodyA's origin. |
| [localAnchorB](LowLevelPhysics2D.PhysicsFixedJointDefinition-localAnchorB.md) | The local anchor frame constraint relative to bodyB's origin. |
| [torqueThreshold](LowLevelPhysics2D.PhysicsFixedJointDefinition-torqueThreshold.md) | The torque threshold beyond which a joint event will be produced. |
| [tuningDamping](LowLevelPhysics2D.PhysicsFixedJointDefinition-tuningDamping.md) | Controls the joint stiffness damping, non-dimensional. Use 1 for critical damping. |
| [tuningFrequency](LowLevelPhysics2D.PhysicsFixedJointDefinition-tuningFrequency.md) | Controls the joint stiffness frequency, in cycles per second. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsFixedJointDefinition](LowLevelPhysics2D.PhysicsFixedJointDefinition-ctor.md) | Create a default PhysicsFixedJoint definition. |
