---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsRelativeJointDefinition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsRelativeJointDefinition.html"
source_sha256: 9784da65417b15fc6dba570ac58a45f62c3eb8ac7f25d0cf2b503d4ddbbc1af6
---

# PhysicsRelativeJointDefinition

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A joint definition used to specify properties when creating a [PhysicsRelativeJoint](LowLevelPhysics2D.PhysicsRelativeJoint.md).

### Static Properties

| Property | Description |
| --- | --- |
| [defaultDefinition](LowLevelPhysics2D.PhysicsRelativeJointDefinition-defaultDefinition.md) | Create a default PhysicsRelativeJoint definition. |

### Properties

| Property | Description |
| --- | --- |
| [angularVelocity](LowLevelPhysics2D.PhysicsRelativeJointDefinition-angularVelocity.md) | The desired angular velocity. |
| [bodyA](LowLevelPhysics2D.PhysicsRelativeJointDefinition-bodyA.md) | The first body the joint constrains. |
| [bodyB](LowLevelPhysics2D.PhysicsRelativeJointDefinition-bodyB.md) | The second body the joint constrains. |
| [collideConnected](LowLevelPhysics2D.PhysicsRelativeJointDefinition-collideConnected.md) | Whether the shapes on the pair of bodies can come into contact. |
| [drawScale](LowLevelPhysics2D.PhysicsRelativeJointDefinition-drawScale.md) | Controls the scaling of the joint drawing. Not all joints have scalable elements but those that do will use this scaling. |
| [forceThreshold](LowLevelPhysics2D.PhysicsRelativeJointDefinition-forceThreshold.md) | The force threshold beyond which a joint event will be produced. |
| [linearVelocity](LowLevelPhysics2D.PhysicsRelativeJointDefinition-linearVelocity.md) | The desired linear velocity. |
| [localAnchorA](LowLevelPhysics2D.PhysicsRelativeJointDefinition-localAnchorA.md) | The local anchor frame constraint relative to bodyA's origin. |
| [localAnchorB](LowLevelPhysics2D.PhysicsRelativeJointDefinition-localAnchorB.md) | The local anchor frame constraint relative to bodyB's origin. |
| [maxForce](LowLevelPhysics2D.PhysicsRelativeJointDefinition-maxForce.md) | The maximum linear force, usually in newtons. A value of zero is a special case which turns the limit off. |
| [maxTorque](LowLevelPhysics2D.PhysicsRelativeJointDefinition-maxTorque.md) | The maximum torque, usually in newton-meters. A value of zero is a special case which turns the limit off. |
| [springAngularDamping](LowLevelPhysics2D.PhysicsRelativeJointDefinition-springAngularDamping.md) | The spring angular damping. Use 1 for critical damping. |
| [springAngularFrequency](LowLevelPhysics2D.PhysicsRelativeJointDefinition-springAngularFrequency.md) | The spring angular frequency, in cycles per second. A value of zero is a special case which turns the angular spring off. |
| [springLinearDamping](LowLevelPhysics2D.PhysicsRelativeJointDefinition-springLinearDamping.md) | The spring linear damping. Use 1 for critical damping. |
| [springLinearFrequency](LowLevelPhysics2D.PhysicsRelativeJointDefinition-springLinearFrequency.md) | The spring linear frequency, in cycles per second. A value of zero is a special case which turns the linear spring off. |
| [springMaxForce](LowLevelPhysics2D.PhysicsRelativeJointDefinition-springMaxForce.md) | The spring maximum linear force, usually in newtons. A value of zero is a special case which turns the force limit off. |
| [springMaxTorque](LowLevelPhysics2D.PhysicsRelativeJointDefinition-springMaxTorque.md) | The spring maximum torque, usually in newton-meters. A value of zero is a special case which turns the torque limit off. |
| [torqueThreshold](LowLevelPhysics2D.PhysicsRelativeJointDefinition-torqueThreshold.md) | The torque threshold beyond which a joint event will be produced. |
| [tuningDamping](LowLevelPhysics2D.PhysicsRelativeJointDefinition-tuningDamping.md) | Controls the joint stiffness damping, non-dimensional. Use 1 for critical damping. |
| [tuningFrequency](LowLevelPhysics2D.PhysicsRelativeJointDefinition-tuningFrequency.md) | Controls the joint stiffness frequency, in cycles per second. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsRelativeJointDefinition](LowLevelPhysics2D.PhysicsRelativeJointDefinition-ctor.md) | Create a default PhysicsRelativeJoint definition. |
