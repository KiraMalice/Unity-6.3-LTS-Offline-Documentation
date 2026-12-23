---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsJoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsJoint.html"
source_sha256: 940c3359a92e9e4627c2530f4b5779406357f3bb550af8cb9cf6feb423da0e24
---

# PhysicsJoint

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A joint is used to constrain bodies to the world or to each other in various ways.
A joint is automatically destroyed when either body it is attached to is destroyed. A joint cannot exist unattached from a body.

### Properties

| Property | Description |
| --- | --- |
| [bodyA](LowLevelPhysics2D.PhysicsJoint-bodyA.md) | The first body the joint constrains. |
| [bodyB](LowLevelPhysics2D.PhysicsJoint-bodyB.md) | The second body the joint constrains. |
| [callbackTarget](LowLevelPhysics2D.PhysicsJoint-callbackTarget.md) | Get/Set the System.Object object that event callbacks for this joint will be sent to. Care should be taken with any System.Object assigned as a callback target that isn't a UnityEngine.Object as this assignment will not in itself keep the object alive and can be garbage collected. To avoid this, you should have at least a single reference to the object in your code. This includes the following events: - A JointThresholdEvent with call IJointThresholdCallback. |
| [collideConnected](LowLevelPhysics2D.PhysicsJoint-collideConnected.md) | Whether the shapes on the pair of bodies can come into contact. |
| [currentAngularSeparationError](LowLevelPhysics2D.PhysicsJoint-currentAngularSeparationError.md) | Get the current angular separation error for this joint, in degrees. This does not consider admissible movement. |
| [currentConstraintForce](LowLevelPhysics2D.PhysicsJoint-currentConstraintForce.md) | Get the current constraint force used by the joint, usually in newtons. |
| [currentConstraintTorque](LowLevelPhysics2D.PhysicsJoint-currentConstraintTorque.md) | Get the current constraint torque used by the joint, usually in newton-meters. |
| [currentLinearSeparationError](LowLevelPhysics2D.PhysicsJoint-currentLinearSeparationError.md) | Get the current linear separation error for this joint, usually in meters. This does not consider admissible movement. |
| [drawScale](LowLevelPhysics2D.PhysicsJoint-drawScale.md) | Controls the scaling of the joint drawing. Not all joints have scalable elements but those that do will use this scaling. |
| [forceThreshold](LowLevelPhysics2D.PhysicsJoint-forceThreshold.md) | The force threshold beyond which a joint event will be produced. |
| [isOwned](LowLevelPhysics2D.PhysicsJoint-isOwned.md) | Get if the joint is owned. See PhysicsJoint.SetOwner. |
| [isValid](LowLevelPhysics2D.PhysicsJoint-isValid.md) | Checks if the joint is valid. |
| [jointType](LowLevelPhysics2D.PhysicsJoint-jointType.md) | Gets the joint type. See JointType. |
| [localAnchorA](LowLevelPhysics2D.PhysicsJoint-localAnchorA.md) | The local anchor frame constraint relative to bodyA's origin. |
| [localAnchorB](LowLevelPhysics2D.PhysicsJoint-localAnchorB.md) | The local anchor frame constraint relative to bodyB's origin. |
| [ownerUserData](LowLevelPhysics2D.PhysicsJoint-ownerUserData.md) | Get PhysicsUserData that can be used for any purpose, typically by the owner only. |
| [torqueThreshold](LowLevelPhysics2D.PhysicsJoint-torqueThreshold.md) | The torque threshold beyond which a joint event will be produced. |
| [tuningDamping](LowLevelPhysics2D.PhysicsJoint-tuningDamping.md) | Controls the joint stiffness damping, non-dimensional. Use 1 for critical damping. |
| [tuningFrequency](LowLevelPhysics2D.PhysicsJoint-tuningFrequency.md) | Controls the joint stiffness frequency, in cycles per second. |
| [userData](LowLevelPhysics2D.PhysicsJoint-userData.md) | Get/Set PhysicsUserData that can be used for any purpose. The physics system doesn't use this data, it is entirely for custom use. |
| [world](LowLevelPhysics2D.PhysicsJoint-world.md) | Get the world the body is attached to. |

### Public Methods

| Method | Description |
| --- | --- |
| [Destroy](LowLevelPhysics2D.PhysicsJoint.Destroy.md) | Destroy the joint. If the object is owned with PhysicsJoint.SetOwner then you must provide the owner key it returned. Failing to do so will return a warning and the joint will not be destroyed. |
| [Draw](LowLevelPhysics2D.PhysicsJoint.Draw.md) | Draw a PhysicsJoint that visually represents its current state in the world. This is only used in the Unity Editor or in a Development Player. |
| [GetOwner](LowLevelPhysics2D.PhysicsJoint.GetOwner.md) | Get the owner object associated with this joint as specified using PhysicsJoint.SetOwner. |
| [SetOwner](LowLevelPhysics2D.PhysicsJoint.SetOwner.md) | Set the (optional) owner object associated with this joint and return an owner key that must be specified when destroying the joint with PhysicsJoint.Destroy. The physics system provides access to all objects, including the ability to destroy them so this feature can be used to stop accidental destruction of objects that are owned by other objects. You can only set the owner once, multiple attempts will produce a warning. The lifetime of the specified owner object is not linked to this joint i.e. this joint will still be owned by the owner object, even if it is destroyed. It is also valid to not specify an owner object (NULL) to simply gain an owner key however it can be useful, if simply for debugging purposes and discovery, to know which object is the owner. |
| [SetOwnerUserData](LowLevelPhysics2D.PhysicsJoint.SetOwnerUserData.md) | Set PhysicsUserData that can be used for any purpose, typically by the owner only. |
| [WakeBodies](LowLevelPhysics2D.PhysicsJoint.WakeBodies.md) | Wake the pair of bodies the joint is constraining. |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateJoint](LowLevelPhysics2D.PhysicsJoint.CreateJoint.md) | Create a PhysicsDistanceJoint in the world. See PhysicsDistanceJoint.Create. |
| [DestroyBatch](LowLevelPhysics2D.PhysicsJoint.DestroyBatch.md) | Destroy a batch of joints. Owned joints will produce a warning and will not be destroyed (see PhysicsJoint.SetOwner). Any invalid joints will be ignored. |
