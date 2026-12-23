---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsFixedJoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsFixedJoint.html"
source_sha256: 8b8d67daa275cabbae68a354946f7c33828aa535135cb5edf7b31e4d88b51fbd
---

# PhysicsFixedJoint

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A joint to constrain a pair of bodies together rigidly.
This constraint provides springs to mimic soft-body simulation.
The approximate solver cannot always hold many bodies together completely rigidly.

### Properties

| Property | Description |
| --- | --- |
| [angularDamping](LowLevelPhysics2D.PhysicsFixedJoint-angularDamping.md) | Angular damping, non-dimensional. Use 1 for critical damping. |
| [angularFrequency](LowLevelPhysics2D.PhysicsFixedJoint-angularFrequency.md) | Angular stiffness in cycles per second. Use zero for maximum stiffness. |
| [bodyA](LowLevelPhysics2D.PhysicsFixedJoint-bodyA.md) | The first body the joint constrains. |
| [bodyB](LowLevelPhysics2D.PhysicsFixedJoint-bodyB.md) | The second body the joint constrains. |
| [callbackTarget](LowLevelPhysics2D.PhysicsFixedJoint-callbackTarget.md) | Get/Set the System.Object that event callbacks for this joint will be sent to. Care should be taken with any System.Object assigned as a callback target that isn't a UnityEngine.Object as this assignment will not in itself keep the object alive and can be garbage collected. To avoid this, you should have at least a single reference to the object in your code. This includes the following events: - A JointThresholdEvent with call IJointThresholdCallback. |
| [collideConnected](LowLevelPhysics2D.PhysicsFixedJoint-collideConnected.md) | Whether the shapes on the pair of bodies can come into contact. |
| [currentAngularSeparationError](LowLevelPhysics2D.PhysicsFixedJoint-currentAngularSeparationError.md) | Get the current angular separation error for this joint, in degrees. This does not consider admissible movement. |
| [currentConstraintForce](LowLevelPhysics2D.PhysicsFixedJoint-currentConstraintForce.md) | Get the current constraint force used by the joint, usually in newtons. |
| [currentConstraintTorque](LowLevelPhysics2D.PhysicsFixedJoint-currentConstraintTorque.md) | Get the current constraint torque used by the joint, usually in newton-meters. |
| [currentLinearSeparationError](LowLevelPhysics2D.PhysicsFixedJoint-currentLinearSeparationError.md) | Get the current linear separation error for this joint, usually in meters. This does not consider admissible movement. |
| [drawScale](LowLevelPhysics2D.PhysicsFixedJoint-drawScale.md) | Controls the scaling of the joint drawing. |
| [forceThreshold](LowLevelPhysics2D.PhysicsFixedJoint-forceThreshold.md) | The force threshold beyond which a joint event will be produced. |
| [isOwned](LowLevelPhysics2D.PhysicsFixedJoint-isOwned.md) | Get if the joint is owned. See PhysicsJoint.SetOwner. |
| [isValid](LowLevelPhysics2D.PhysicsFixedJoint-isValid.md) | Checks if the joint is valid. |
| [jointType](LowLevelPhysics2D.PhysicsFixedJoint-jointType.md) | Gets the joint type. See JointType. |
| [linearDamping](LowLevelPhysics2D.PhysicsFixedJoint-linearDamping.md) | Linear damping, non-dimensional. Use 1 for critical damping. |
| [linearFrequency](LowLevelPhysics2D.PhysicsFixedJoint-linearFrequency.md) | Linear stiffness in cycles per second. Use zero for maximum stiffness. |
| [localAnchorA](LowLevelPhysics2D.PhysicsFixedJoint-localAnchorA.md) | The local anchor frame constraint relative to bodyA's origin. |
| [localAnchorB](LowLevelPhysics2D.PhysicsFixedJoint-localAnchorB.md) | The local anchor frame constraint relative to bodyB's origin. |
| [ownerUserData](LowLevelPhysics2D.PhysicsFixedJoint-ownerUserData.md) | Get PhysicsUserData that can be used for any purpose, typically by the owner only. |
| [torqueThreshold](LowLevelPhysics2D.PhysicsFixedJoint-torqueThreshold.md) | The torque threshold beyond which a joint event will be produced. |
| [tuningDamping](LowLevelPhysics2D.PhysicsFixedJoint-tuningDamping.md) | Controls the joint stiffness damping, non-dimensional. Use 1 for critical damping. |
| [tuningFrequency](LowLevelPhysics2D.PhysicsFixedJoint-tuningFrequency.md) | Controls the joint stiffness frequency, in cycles per second. |
| [userData](LowLevelPhysics2D.PhysicsFixedJoint-userData.md) | Get/Set PhysicsUserData that can be used for any purpose. The physics system doesn't use this data, it is entirely for custom use. |
| [world](LowLevelPhysics2D.PhysicsFixedJoint-world.md) | Get the world the body is attached to. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsFixedJoint](LowLevelPhysics2D.PhysicsFixedJoint-ctor.md) | Create a PhysicsFixedJoint from the specified base joint. The provided joint must be a joint type of PhysicsJoint.JointType.FixedJoint. |

### Public Methods

| Method | Description |
| --- | --- |
| [Destroy](LowLevelPhysics2D.PhysicsFixedJoint.Destroy.md) | Destroy the joint. If the object is owned with PhysicsJoint.SetOwner then you must provide the owner key it returned. Failing to do so will return a warning and the joint will not be destroyed. |
| [Draw](LowLevelPhysics2D.PhysicsFixedJoint.Draw.md) | Draw a PhysicsJoint that visually represents its current state in the world. This is only used in the Unity Editor or in a Development Player. |
| [GetOwner](LowLevelPhysics2D.PhysicsFixedJoint.GetOwner.md) | Get the owner object associated with this joint as specified using PhysicsJoint.SetOwner. |
| [SetOwner](LowLevelPhysics2D.PhysicsFixedJoint.SetOwner.md) | Set the (optional) owner object associated with this joint and return an owner key that must be specified when destroying the joint with PhysicsJoint.Destroy. The physics system provides access to all objects, including the ability to destroy them so this feature can be used to stop accidental destruction of objects that are owned by other objects. You can only set the owner once, multiple attempts will produce a warning. The lifetime of the specified owner object is not linked to this joint i.e. this joint will still be owned by the owner object, even if it is destroyed. It is also valid to not specify an owner object (NULL) to simply gain an owner key however it can be useful, if simply for debugging purposes and discovery, to know which object is the owner. |
| [SetOwnerUserData](LowLevelPhysics2D.PhysicsFixedJoint.SetOwnerUserData.md) | Set PhysicsUserData that can be used for any purpose, typically by the owner only. |
| [WakeBodies](LowLevelPhysics2D.PhysicsFixedJoint.WakeBodies.md) | Wake the pair of bodies the joint is constraining. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](LowLevelPhysics2D.PhysicsFixedJoint.Create.md) | Create a PhysicsFixedJoint in the specified world. |
| [DestroyBatch](LowLevelPhysics2D.PhysicsFixedJoint.DestroyBatch.md) | Destroy a batch of joints. Owned joints will produce a warning and will not be destroyed (see PhysicsJoint.SetOwner). Any invalid joints will be ignored. |

### Operators

| Operator | Description |
| --- | --- |
| [PhysicsFixedJoint](LowLevelPhysics2D.PhysicsFixedJoint-operator_PhysicsJoint.md) | Cast to a PhysicsFixedJoint from the base PhysicsJoint. The provided joint must be a joint type of PhysicsJoint.JointType.FixedJoint. |
| [PhysicsJoint](LowLevelPhysics2D.PhysicsFixedJoint-operator_PhysicsFixedJoint.md) | Cast to the base PhysicsJoint. |
