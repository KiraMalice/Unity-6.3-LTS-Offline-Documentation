---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsIgnoreJoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsIgnoreJoint.html"
source_sha256: 374263771e51f8ad6e33c301bbf48a4077ad828167a6e102eff685c3148f6af4
---

# PhysicsIgnoreJoint

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A joint used to ignore collision between two specific bodies.
As a side effect of being a joint, it also keeps the two bodies in the same simulation island meaning they'll wake/sleep at the same time and be solved together on the same thread.

### Properties

| Property | Description |
| --- | --- |
| [bodyA](LowLevelPhysics2D.PhysicsIgnoreJoint-bodyA.md) | The first body the joint constrains. |
| [bodyB](LowLevelPhysics2D.PhysicsIgnoreJoint-bodyB.md) | The second body the joint constrains. |
| [callbackTarget](LowLevelPhysics2D.PhysicsIgnoreJoint-callbackTarget.md) | Get/Set the System.Object that event callbacks for this joint will be sent to. Care should be taken with any System.Object assigned as a callback target that isn't a UnityEngine.Object as this assignment will not in itself keep the object alive and can be garbage collected. To avoid this, you should have at least a single reference to the object in your code. This includes the following events: - A JointThresholdEvent with call IJointThresholdCallback. |
| [collideConnected](LowLevelPhysics2D.PhysicsIgnoreJoint-collideConnected.md) | This is unused in this specific joint and is always false. Typically this gets whether the shapes on the pair of bodies can come into contact. |
| [currentAngularSeparationError](LowLevelPhysics2D.PhysicsIgnoreJoint-currentAngularSeparationError.md) | This is unused in this specific joint. Typically this would get the current angular separation error for this joint. |
| [currentConstraintForce](LowLevelPhysics2D.PhysicsIgnoreJoint-currentConstraintForce.md) | This is unused in this specific joint. Typically this would get the current constraint force used by the joint, usually in newtons. |
| [currentConstraintTorque](LowLevelPhysics2D.PhysicsIgnoreJoint-currentConstraintTorque.md) | This is unused in this specific joint. Typically this would get the current constraint torque used by the joint, usually in newton-meters. |
| [currentLinearSeparationError](LowLevelPhysics2D.PhysicsIgnoreJoint-currentLinearSeparationError.md) | This is unused in this specific joint. Typically this would get the current linear separation error for this joint. |
| [drawScale](LowLevelPhysics2D.PhysicsIgnoreJoint-drawScale.md) | This is unused in this specific joint. Typically this would control the scaling of the joint drawing. |
| [forceThreshold](LowLevelPhysics2D.PhysicsIgnoreJoint-forceThreshold.md) | This is unused in this specific joint. Typically this is the force threshold beyond which a joint event will be produced. |
| [isOwned](LowLevelPhysics2D.PhysicsIgnoreJoint-isOwned.md) | Get if the joint is owned. See PhysicsJoint.SetOwner. |
| [isValid](LowLevelPhysics2D.PhysicsIgnoreJoint-isValid.md) | Checks if the joint is valid. |
| [jointType](LowLevelPhysics2D.PhysicsIgnoreJoint-jointType.md) | Gets the joint type. See JointType. |
| [localAnchorA](LowLevelPhysics2D.PhysicsIgnoreJoint-localAnchorA.md) | This is unused in this specific joint. Typically this is the local anchor frame constraint relative to bodyA's origin. |
| [localAnchorB](LowLevelPhysics2D.PhysicsIgnoreJoint-localAnchorB.md) | This is unused in this specific joint. Typically this is the local anchor frame constraint relative to bodyB's origin. |
| [ownerUserData](LowLevelPhysics2D.PhysicsIgnoreJoint-ownerUserData.md) | Get PhysicsUserData that can be used for any purpose, typically by the owner only. |
| [torqueThreshold](LowLevelPhysics2D.PhysicsIgnoreJoint-torqueThreshold.md) | This is unused in this specific joint. Typically this is the torque threshold beyond which a joint event will be produced. |
| [tuningDamping](LowLevelPhysics2D.PhysicsIgnoreJoint-tuningDamping.md) | This is unused in this specific joint. Typically this would control the joint stiffness damping, non-dimensional. Use 1 for critical damping. |
| [tuningFrequency](LowLevelPhysics2D.PhysicsIgnoreJoint-tuningFrequency.md) | This is unused in this specific joint. Typically this would control the joint stiffness frequency, in cycles per second. |
| [userData](LowLevelPhysics2D.PhysicsIgnoreJoint-userData.md) | Get/Set PhysicsUserData that can be used for any purpose. The physics system doesn't use this data, it is entirely for custom use. |
| [world](LowLevelPhysics2D.PhysicsIgnoreJoint-world.md) | Get the world the body is attached to. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsIgnoreJoint](LowLevelPhysics2D.PhysicsIgnoreJoint-ctor.md) | Create a PhysicsIgnoreJoint from the specified base joint. The provided joint must be a joint type of PhysicsJoint.JointType.IgnoreJoint. |

### Public Methods

| Method | Description |
| --- | --- |
| [Destroy](LowLevelPhysics2D.PhysicsIgnoreJoint.Destroy.md) | Destroy the joint. If the object is owned with PhysicsJoint.SetOwner then you must provide the owner key it returned. Failing to do so will return a warning and the joint will not be destroyed. |
| [Draw](LowLevelPhysics2D.PhysicsIgnoreJoint.Draw.md) | Draw a PhysicsJoint that visually represents its current state in the world. This is only used in the Unity Editor or in a Development Player. |
| [GetOwner](LowLevelPhysics2D.PhysicsIgnoreJoint.GetOwner.md) | Get the owner object associated with this joint as specified using PhysicsJoint.SetOwner. |
| [SetOwner](LowLevelPhysics2D.PhysicsIgnoreJoint.SetOwner.md) | Set the (optional) owner object associated with this joint and return an owner key that must be specified when destroying the joint with PhysicsJoint.Destroy. The physics system provides access to all objects, including the ability to destroy them so this feature can be used to stop accidental destruction of objects that are owned by other objects. You can only set the owner once, multiple attempts will produce a warning. The lifetime of the specified owner object is not linked to this joint i.e. this joint will still be owned by the owner object, even if it is destroyed. It is also valid to not specify an owner object (NULL) to simply gain an owner key however it can be useful, if simply for debugging purposes and discovery, to know which object is the owner. |
| [SetOwnerUserData](LowLevelPhysics2D.PhysicsIgnoreJoint.SetOwnerUserData.md) | Set PhysicsUserData that can be used for any purpose, typically by the owner only. |
| [WakeBodies](LowLevelPhysics2D.PhysicsIgnoreJoint.WakeBodies.md) | Wake the pair of bodies the joint is constraining. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](LowLevelPhysics2D.PhysicsIgnoreJoint.Create.md) | Create a PhysicsIgnoreJoint in the specified world. |
| [DestroyBatch](LowLevelPhysics2D.PhysicsIgnoreJoint.DestroyBatch.md) | Destroy a batch of joints. Owned joints will produce a warning and will not be destroyed (see PhysicsJoint.SetOwner). Any invalid joints will be ignored. |

### Operators

| Operator | Description |
| --- | --- |
| [PhysicsIgnoreJoint](LowLevelPhysics2D.PhysicsIgnoreJoint-operator_PhysicsJoint.md) | Cast to a PhysicsIgnoreJoint from the base PhysicsJoint. The provided joint must be a joint type of PhysicsJoint.JointType.IgnoreJoint. |
| [PhysicsJoint](LowLevelPhysics2D.PhysicsIgnoreJoint-operator_PhysicsIgnoreJoint.md) | Cast to the base PhysicsJoint. |
