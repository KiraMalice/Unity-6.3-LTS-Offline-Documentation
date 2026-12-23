---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsDistanceJoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsDistanceJoint.html"
source_sha256: 5feb2f4f4ee3b67dd7c1ac576a444cbff9181b764ac6cfda6cca4f7b3f44c32a
---

# PhysicsDistanceJoint

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Connects an anchor point on body A with an anchor point on body B via a line segment of a specified distance.

### Properties

| Property | Description |
| --- | --- |
| [bodyA](LowLevelPhysics2D.PhysicsDistanceJoint-bodyA.md) | The first body the joint constrains. |
| [bodyB](LowLevelPhysics2D.PhysicsDistanceJoint-bodyB.md) | The second body the joint constrains. |
| [callbackTarget](LowLevelPhysics2D.PhysicsDistanceJoint-callbackTarget.md) | Get/Set the System.Object that event callbacks for this joint will be sent to. Care should be taken with any System.Object assigned as a callback target that isn't a UnityEngine.Object as this assignment will not in itself keep the object alive and can be garbage collected. To avoid this, you should have at least a single reference to the object in your code. This includes the following events: - A JointThresholdEvent with call IJointThresholdCallback. |
| [collideConnected](LowLevelPhysics2D.PhysicsDistanceJoint-collideConnected.md) | Whether the shapes on the pair of bodies can come into contact. |
| [currentAngularSeparationError](LowLevelPhysics2D.PhysicsDistanceJoint-currentAngularSeparationError.md) | Get the current angular separation error for this joint, in degrees. This does not consider admissible movement. |
| [currentConstraintForce](LowLevelPhysics2D.PhysicsDistanceJoint-currentConstraintForce.md) | Get the current constraint force used by the joint, usually in newtons. |
| [currentConstraintTorque](LowLevelPhysics2D.PhysicsDistanceJoint-currentConstraintTorque.md) | Get the current constraint torque used by the joint, usually in newton-meters. |
| [currentDistance](LowLevelPhysics2D.PhysicsDistanceJoint-currentDistance.md) | Get the current distance. |
| [currentLinearSeparationError](LowLevelPhysics2D.PhysicsDistanceJoint-currentLinearSeparationError.md) | Get the current linear separation error for this joint, usually in meters. This does not consider admissible movement. |
| [currentMotorForce](LowLevelPhysics2D.PhysicsDistanceJoint-currentMotorForce.md) | The current motor force, usually in newtons. |
| [distance](LowLevelPhysics2D.PhysicsDistanceJoint-distance.md) | The desired distance constraint i.e. the rest length of this joint. This has a lower stable limit of just above zero. |
| [drawScale](LowLevelPhysics2D.PhysicsDistanceJoint-drawScale.md) | Controls the scaling of the joint drawing. |
| [enableLimit](LowLevelPhysics2D.PhysicsDistanceJoint-enableLimit.md) | Enable/Disable the joint distance limit. |
| [enableMotor](LowLevelPhysics2D.PhysicsDistanceJoint-enableMotor.md) | Enable/Disable the joint motor. |
| [enableSpring](LowLevelPhysics2D.PhysicsDistanceJoint-enableSpring.md) | Enable/Disable the spring behaviour. If false then the joint will be rigid, overriding the limit and motor. |
| [forceThreshold](LowLevelPhysics2D.PhysicsDistanceJoint-forceThreshold.md) | The force threshold beyond which a joint event will be produced. |
| [isOwned](LowLevelPhysics2D.PhysicsDistanceJoint-isOwned.md) | Get if the joint is owned. See PhysicsJoint.SetOwner. |
| [isValid](LowLevelPhysics2D.PhysicsDistanceJoint-isValid.md) | Checks if the joint is valid. |
| [jointType](LowLevelPhysics2D.PhysicsDistanceJoint-jointType.md) | Gets the joint type. See JointType. |
| [localAnchorA](LowLevelPhysics2D.PhysicsDistanceJoint-localAnchorA.md) | The local anchor frame constraint relative to bodyA's origin. |
| [localAnchorB](LowLevelPhysics2D.PhysicsDistanceJoint-localAnchorB.md) | The local anchor frame constraint relative to bodyB's origin. |
| [maxDistanceLimit](LowLevelPhysics2D.PhysicsDistanceJoint-maxDistanceLimit.md) | Maximum distance limit of this joint. Must be greater than or equal to the minimum length. |
| [maxMotorForce](LowLevelPhysics2D.PhysicsDistanceJoint-maxMotorForce.md) | The maximum force the motor can apply, usually in newtons. |
| [minDistanceLimit](LowLevelPhysics2D.PhysicsDistanceJoint-minDistanceLimit.md) | Minimum distance limit of this joint. This will be clamped to a lower stable limit. |
| [motorSpeed](LowLevelPhysics2D.PhysicsDistanceJoint-motorSpeed.md) | The desired motor speed, usually in meters per second. |
| [ownerUserData](LowLevelPhysics2D.PhysicsDistanceJoint-ownerUserData.md) | Get PhysicsUserData that can be used for any purpose, typically by the owner only. |
| [springDamping](LowLevelPhysics2D.PhysicsDistanceJoint-springDamping.md) | The spring linear damping, non-dimensional. |
| [springFrequency](LowLevelPhysics2D.PhysicsDistanceJoint-springFrequency.md) | The spring linear stiffness frequency, in cycles per second. |
| [springLowerForce](LowLevelPhysics2D.PhysicsDistanceJoint-springLowerForce.md) | The lower spring force controls how much tension the spring can sustain. |
| [springUpperForce](LowLevelPhysics2D.PhysicsDistanceJoint-springUpperForce.md) | The upper spring force controls how much compression the spring can sustain. |
| [torqueThreshold](LowLevelPhysics2D.PhysicsDistanceJoint-torqueThreshold.md) | The torque threshold beyond which a joint event will be produced. |
| [tuningDamping](LowLevelPhysics2D.PhysicsDistanceJoint-tuningDamping.md) | Controls the joint stiffness damping, non-dimensional. Use 1 for critical damping. |
| [tuningFrequency](LowLevelPhysics2D.PhysicsDistanceJoint-tuningFrequency.md) | Controls the joint stiffness frequency, in cycles per second. |
| [userData](LowLevelPhysics2D.PhysicsDistanceJoint-userData.md) | Get/Set PhysicsUserData that can be used for any purpose. The physics system doesn't use this data, it is entirely for custom use. |
| [world](LowLevelPhysics2D.PhysicsDistanceJoint-world.md) | Get the world the body is attached to. |

### Public Methods

| Method | Description |
| --- | --- |
| [Destroy](LowLevelPhysics2D.PhysicsDistanceJoint.Destroy.md) | Destroy the joint. If the object is owned with PhysicsJoint.SetOwner then you must provide the owner key it returned. Failing to do so will return a warning and the joint will not be destroyed. |
| [Draw](LowLevelPhysics2D.PhysicsDistanceJoint.Draw.md) | Draw a PhysicsJoint that visually represents its current state in the world. This is only used in the Unity Editor or in a Development Player. |
| [GetOwner](LowLevelPhysics2D.PhysicsDistanceJoint.GetOwner.md) | Get the owner object associated with this joint as specified using PhysicsJoint.SetOwner. |
| [SetOwner](LowLevelPhysics2D.PhysicsDistanceJoint.SetOwner.md) | Set the (optional) owner object associated with this joint and return an owner key that must be specified when destroying the joint with PhysicsJoint.Destroy. The physics system provides access to all objects, including the ability to destroy them so this feature can be used to stop accidental destruction of objects that are owned by other objects. You can only set the owner once, multiple attempts will produce a warning. The lifetime of the specified owner object is not linked to this joint i.e. this joint will still be owned by the owner object, even if it is destroyed. It is also valid to not specify an owner object (NULL) to simply gain an owner key however it can be useful, if simply for debugging purposes and discovery, to know which object is the owner. |
| [SetOwnerUserData](LowLevelPhysics2D.PhysicsDistanceJoint.SetOwnerUserData.md) | Set PhysicsUserData that can be used for any purpose, typically by the owner only. |
| [WakeBodies](LowLevelPhysics2D.PhysicsDistanceJoint.WakeBodies.md) | Wake the pair of bodies the joint is constraining. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](LowLevelPhysics2D.PhysicsDistanceJoint.Create.md) | Create a PhysicsDistanceJoint in the specified world. |
| [DestroyBatch](LowLevelPhysics2D.PhysicsDistanceJoint.DestroyBatch.md) | Destroy a batch of joints. Owned joints will produce a warning and will not be destroyed (see PhysicsJoint.SetOwner). Any invalid joints will be ignored. |

### Operators

| Operator | Description |
| --- | --- |
| [PhysicsDistanceJoint](LowLevelPhysics2D.PhysicsDistanceJoint-operator_PhysicsJoint.md) | Cast to a PhysicsDistanceJoint from the base PhysicsJoint. The provided joint must be a joint type of PhysicsJoint.JointType.DistanceJoint. |
| [PhysicsJoint](LowLevelPhysics2D.PhysicsDistanceJoint-operator_PhysicsDistanceJoint.md) | Cast to the base PhysicsJoint. |
