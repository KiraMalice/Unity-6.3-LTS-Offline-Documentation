---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsRelativeJoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsRelativeJoint.html"
source_sha256: 94e5409f95159fb988e7849c0c7e106a6cfc92faa00c89f1feddf034d2efde7b
---

# PhysicsRelativeJoint

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A joint constraint used to control the relative movement two bodies while still being responsive to collisions.
A spring controls the position and rotation and velocity control allows for simulated friction such as seen in top-down games.
A typical usage is to control the movement of a dynamic body with respect to the ground.

### Properties

| Property | Description |
| --- | --- |
| [angularVelocity](LowLevelPhysics2D.PhysicsRelativeJoint-angularVelocity.md) | The desired angular velocity. |
| [bodyA](LowLevelPhysics2D.PhysicsRelativeJoint-bodyA.md) | The first body the joint constrains. |
| [bodyB](LowLevelPhysics2D.PhysicsRelativeJoint-bodyB.md) | The second body the joint constrains. |
| [callbackTarget](LowLevelPhysics2D.PhysicsRelativeJoint-callbackTarget.md) | Get/Set the System.Object that event callbacks for this joint will be sent to. Care should be taken with any System.Object assigned as a callback target that isn't a UnityEngine.Object as this assignment will not in itself keep the object alive and can be garbage collected. To avoid this, you should have at least a single reference to the object in your code. This includes the following events: - A JointThresholdEvent with call IJointThresholdCallback. |
| [collideConnected](LowLevelPhysics2D.PhysicsRelativeJoint-collideConnected.md) | Whether the shapes on the pair of bodies can come into contact. |
| [currentAngularSeparationError](LowLevelPhysics2D.PhysicsRelativeJoint-currentAngularSeparationError.md) | Get the current angular separation error for this joint, in degrees. This does not consider admissible movement. |
| [currentConstraintForce](LowLevelPhysics2D.PhysicsRelativeJoint-currentConstraintForce.md) | Get the current constraint force used by the joint, usually in newtons. |
| [currentConstraintTorque](LowLevelPhysics2D.PhysicsRelativeJoint-currentConstraintTorque.md) | Get the current constraint torque used by the joint, usually in newton-meters. |
| [currentLinearSeparationError](LowLevelPhysics2D.PhysicsRelativeJoint-currentLinearSeparationError.md) | Get the current linear separation error for this joint, usually in meters. This does not consider admissible movement. |
| [drawScale](LowLevelPhysics2D.PhysicsRelativeJoint-drawScale.md) | Controls the scaling of the joint drawing. |
| [forceThreshold](LowLevelPhysics2D.PhysicsRelativeJoint-forceThreshold.md) | The force threshold beyond which a joint event will be produced. |
| [isOwned](LowLevelPhysics2D.PhysicsRelativeJoint-isOwned.md) | Get if the joint is owned. See PhysicsJoint.SetOwner. |
| [isValid](LowLevelPhysics2D.PhysicsRelativeJoint-isValid.md) | Checks if the joint is valid. |
| [jointType](LowLevelPhysics2D.PhysicsRelativeJoint-jointType.md) | Gets the joint type. See JointType. |
| [linearVelocity](LowLevelPhysics2D.PhysicsRelativeJoint-linearVelocity.md) | The desired linear velocity. |
| [localAnchorA](LowLevelPhysics2D.PhysicsRelativeJoint-localAnchorA.md) | The local anchor frame constraint relative to bodyA's origin. |
| [localAnchorB](LowLevelPhysics2D.PhysicsRelativeJoint-localAnchorB.md) | The local anchor frame constraint relative to bodyB's origin. |
| [maxForce](LowLevelPhysics2D.PhysicsRelativeJoint-maxForce.md) | The maximum linear force, usually in newtons. A value of zero is a special case which turns the limit off. |
| [maxTorque](LowLevelPhysics2D.PhysicsRelativeJoint-maxTorque.md) | The maximum torque, usually in newton-meters. A value of zero is a special case which turns the limit off. |
| [ownerUserData](LowLevelPhysics2D.PhysicsRelativeJoint-ownerUserData.md) | Get PhysicsUserData that can be used for any purpose, typically by the owner only. |
| [springAngularDamping](LowLevelPhysics2D.PhysicsRelativeJoint-springAngularDamping.md) | The spring angular damping. |
| [springAngularFrequency](LowLevelPhysics2D.PhysicsRelativeJoint-springAngularFrequency.md) | The spring angular frequency, in cycles per second. A value of zero is a special case which turns the angular spring off. |
| [springLinearDamping](LowLevelPhysics2D.PhysicsRelativeJoint-springLinearDamping.md) | The spring linear damping. |
| [springLinearFrequency](LowLevelPhysics2D.PhysicsRelativeJoint-springLinearFrequency.md) | The spring linear frequency, in cycles per second. A value of zero is a special case which turns the linear spring off. |
| [springMaxForce](LowLevelPhysics2D.PhysicsRelativeJoint-springMaxForce.md) | The spring maximum linear force, usually in newtons. A value of zero is a special case which turns the force limit off. |
| [springMaxTorque](LowLevelPhysics2D.PhysicsRelativeJoint-springMaxTorque.md) | The spring maximum torque, usually in newton-meters. A value of zero is a special case which turns the torque limit off. |
| [torqueThreshold](LowLevelPhysics2D.PhysicsRelativeJoint-torqueThreshold.md) | The torque threshold beyond which a joint event will be produced. |
| [tuningDamping](LowLevelPhysics2D.PhysicsRelativeJoint-tuningDamping.md) | Controls the joint stiffness damping, non-dimensional. Use 1 for critical damping. |
| [tuningFrequency](LowLevelPhysics2D.PhysicsRelativeJoint-tuningFrequency.md) | Controls the joint stiffness frequency, in cycles per second. |
| [userData](LowLevelPhysics2D.PhysicsRelativeJoint-userData.md) | Get/Set PhysicsUserData that can be used for any purpose. The physics system doesn't use this data, it is entirely for custom use. |
| [world](LowLevelPhysics2D.PhysicsRelativeJoint-world.md) | Get the world the body is attached to. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsRelativeJoint](LowLevelPhysics2D.PhysicsRelativeJoint-ctor.md) | Create a PhysicsRelativeJoint from the specified base joint. The provided joint must be a joint type of PhysicsJoint.JointType.RelativeJoint. |

### Public Methods

| Method | Description |
| --- | --- |
| [Destroy](LowLevelPhysics2D.PhysicsRelativeJoint.Destroy.md) | Destroy the joint. If the object is owned with PhysicsJoint.SetOwner then you must provide the owner key it returned. Failing to do so will return a warning and the joint will not be destroyed. |
| [Draw](LowLevelPhysics2D.PhysicsRelativeJoint.Draw.md) | Draw a PhysicsJoint that visually represents its current state in the world. This is only used in the Unity Editor or in a Development Player. |
| [GetOwner](LowLevelPhysics2D.PhysicsRelativeJoint.GetOwner.md) | Get the owner object associated with this joint as specified using PhysicsJoint.SetOwner. |
| [SetOwner](LowLevelPhysics2D.PhysicsRelativeJoint.SetOwner.md) | Set the (optional) owner object associated with this joint and return an owner key that must be specified when destroying the joint with PhysicsJoint.Destroy. The physics system provides access to all objects, including the ability to destroy them so this feature can be used to stop accidental destruction of objects that are owned by other objects. You can only set the owner once, multiple attempts will produce a warning. The lifetime of the specified owner object is not linked to this joint i.e. this joint will still be owned by the owner object, even if it is destroyed. It is also valid to not specify an owner object (NULL) to simply gain an owner key however it can be useful, if simply for debugging purposes and discovery, to know which object is the owner. |
| [SetOwnerUserData](LowLevelPhysics2D.PhysicsRelativeJoint.SetOwnerUserData.md) | Set PhysicsUserData that can be used for any purpose, typically by the owner only. |
| [WakeBodies](LowLevelPhysics2D.PhysicsRelativeJoint.WakeBodies.md) | Wake the pair of bodies the joint is constraining. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](LowLevelPhysics2D.PhysicsRelativeJoint.Create.md) | Create a PhysicsRelativeJoint in the specified world. |
| [DestroyBatch](LowLevelPhysics2D.PhysicsRelativeJoint.DestroyBatch.md) | Destroy a batch of joints. Owned joints will produce a warning and will not be destroyed (see PhysicsJoint.SetOwner). Any invalid joints will be ignored. |

### Operators

| Operator | Description |
| --- | --- |
| [PhysicsJoint](LowLevelPhysics2D.PhysicsRelativeJoint-operator_PhysicsRelativeJoint.md) | Cast to the base PhysicsJoint. |
| [PhysicsRelativeJoint](LowLevelPhysics2D.PhysicsRelativeJoint-operator_PhysicsJoint.md) | Cast to a PhysicsRelativeJoint from the base PhysicsJoint. The provided joint must be a joint type of PhysicsJoint.JointType.RelativeJoint. |
