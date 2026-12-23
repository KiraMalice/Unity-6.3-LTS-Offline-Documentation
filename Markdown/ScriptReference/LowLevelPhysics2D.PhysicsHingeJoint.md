---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsHingeJoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsHingeJoint.html"
source_sha256: 82a8949c58d822cfcee09d4d84c66fb7100621358045cac8bb8fa7c7876f5357
---

# PhysicsHingeJoint

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A joint where an anchor point on body B is fixed to an anchor point on body A.
This joint allows relative rotation.

### Properties

| Property | Description |
| --- | --- |
| [angle](LowLevelPhysics2D.PhysicsHingeJoint-angle.md) | Get the current angle of the joint, in degrees. |
| [bodyA](LowLevelPhysics2D.PhysicsHingeJoint-bodyA.md) | The first body the joint constrains. |
| [bodyB](LowLevelPhysics2D.PhysicsHingeJoint-bodyB.md) | The second body the joint constrains. |
| [callbackTarget](LowLevelPhysics2D.PhysicsHingeJoint-callbackTarget.md) | Get/Set the System.Object that event callbacks for this joint will be sent to. Care should be taken with any System.Object assigned as a callback target that isn't a UnityEngine.Object as this assignment will not in itself keep the object alive and can be garbage collected. To avoid this, you should have at least a single reference to the object in your code. This includes the following events: - A JointThresholdEvent with call IJointThresholdCallback. |
| [collideConnected](LowLevelPhysics2D.PhysicsHingeJoint-collideConnected.md) | Whether the shapes on the pair of bodies can come into contact. |
| [currentAngularSeparationError](LowLevelPhysics2D.PhysicsHingeJoint-currentAngularSeparationError.md) | Get the current angular separation error for this joint, in degrees. This does not consider admissible movement. |
| [currentConstraintForce](LowLevelPhysics2D.PhysicsHingeJoint-currentConstraintForce.md) | Get the current constraint force used by the joint, usually in newtons. |
| [currentConstraintTorque](LowLevelPhysics2D.PhysicsHingeJoint-currentConstraintTorque.md) | Get the current constraint torque used by the joint, usually in newton-meters. |
| [currentLinearSeparationError](LowLevelPhysics2D.PhysicsHingeJoint-currentLinearSeparationError.md) | Get the current linear separation error for this joint, usually in meters. This does not consider admissible movement. |
| [currentMotorTorque](LowLevelPhysics2D.PhysicsHingeJoint-currentMotorTorque.md) | Get the current motor torque. |
| [drawScale](LowLevelPhysics2D.PhysicsHingeJoint-drawScale.md) | Controls the scaling of the joint drawing. |
| [enableLimit](LowLevelPhysics2D.PhysicsHingeJoint-enableLimit.md) | Enable/Disable the joint rotation limit. |
| [enableMotor](LowLevelPhysics2D.PhysicsHingeJoint-enableMotor.md) | Enable/Disable the joint motor. |
| [enableSpring](LowLevelPhysics2D.PhysicsHingeJoint-enableSpring.md) | Enable/Disable the rotational spring. |
| [enableUnpinned](LowLevelPhysics2D.PhysicsHingeJoint-enableUnpinned.md) | Enable/Disable unpinned mode where only Body A is affected and body B and its local anchor point is ignored. Body B must still be assigned so it is typical to assign a static ground body, preferably shared/reused. |
| [forceThreshold](LowLevelPhysics2D.PhysicsHingeJoint-forceThreshold.md) | The force threshold beyond which a joint event will be produced. |
| [isOwned](LowLevelPhysics2D.PhysicsHingeJoint-isOwned.md) | Get if the joint is owned. See PhysicsJoint.SetOwner. |
| [isValid](LowLevelPhysics2D.PhysicsHingeJoint-isValid.md) | Checks if the joint is valid. |
| [jointType](LowLevelPhysics2D.PhysicsHingeJoint-jointType.md) | Gets the joint type. See JointType. |
| [localAnchorA](LowLevelPhysics2D.PhysicsHingeJoint-localAnchorA.md) | The local anchor frame constraint relative to bodyA's origin. |
| [localAnchorB](LowLevelPhysics2D.PhysicsHingeJoint-localAnchorB.md) | The local anchor frame constraint relative to bodyB's origin. |
| [lowerAngleLimit](LowLevelPhysics2D.PhysicsHingeJoint-lowerAngleLimit.md) | Get the lower angle limit, in degrees. |
| [maxMotorTorque](LowLevelPhysics2D.PhysicsHingeJoint-maxMotorTorque.md) | The maximum torque the motor can apply, usually in newton-meters. |
| [motorSpeed](LowLevelPhysics2D.PhysicsHingeJoint-motorSpeed.md) | The desired motor speed, usually in degrees per second. |
| [ownerUserData](LowLevelPhysics2D.PhysicsHingeJoint-ownerUserData.md) | Get PhysicsUserData that can be used for any purpose, typically by the owner only. |
| [springDamping](LowLevelPhysics2D.PhysicsHingeJoint-springDamping.md) | The spring damping, non-dimensional. |
| [springFrequency](LowLevelPhysics2D.PhysicsHingeJoint-springFrequency.md) | The spring stiffness, in cycles per second. |
| [springTargetAngle](LowLevelPhysics2D.PhysicsHingeJoint-springTargetAngle.md) | The spring target angle, in degrees. |
| [torqueThreshold](LowLevelPhysics2D.PhysicsHingeJoint-torqueThreshold.md) | The torque threshold beyond which a joint event will be produced. |
| [tuningDamping](LowLevelPhysics2D.PhysicsHingeJoint-tuningDamping.md) | Controls the joint stiffness damping, non-dimensional. Use 1 for critical damping. |
| [tuningFrequency](LowLevelPhysics2D.PhysicsHingeJoint-tuningFrequency.md) | Controls the joint stiffness frequency, in cycles per second. |
| [upperAngleLimit](LowLevelPhysics2D.PhysicsHingeJoint-upperAngleLimit.md) | Get the upper angle limit, in degrees. |
| [userData](LowLevelPhysics2D.PhysicsHingeJoint-userData.md) | Get/Set PhysicsUserData that can be used for any purpose. The physics system doesn't use this data, it is entirely for custom use. |
| [world](LowLevelPhysics2D.PhysicsHingeJoint-world.md) | Get the world the body is attached to. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsHingeJoint](LowLevelPhysics2D.PhysicsHingeJoint-ctor.md) | Create a PhysicsHingeJoint from the specified base joint. The provided joint must be a joint type of PhysicsJoint.JointType.HingeJoint. |

### Public Methods

| Method | Description |
| --- | --- |
| [Destroy](LowLevelPhysics2D.PhysicsHingeJoint.Destroy.md) | Destroy the joint. If the object is owned with PhysicsJoint.SetOwner then you must provide the owner key it returned. Failing to do so will return a warning and the joint will not be destroyed. |
| [Draw](LowLevelPhysics2D.PhysicsHingeJoint.Draw.md) | Draw a PhysicsJoint that visually represents its current state in the world. This is only used in the Unity Editor or in a Development Player. |
| [GetOwner](LowLevelPhysics2D.PhysicsHingeJoint.GetOwner.md) | Get the owner object associated with this joint as specified using PhysicsJoint.SetOwner. |
| [SetOwner](LowLevelPhysics2D.PhysicsHingeJoint.SetOwner.md) | Set the (optional) owner object associated with this joint and return an owner key that must be specified when destroying the joint with PhysicsJoint.Destroy. The physics system provides access to all objects, including the ability to destroy them so this feature can be used to stop accidental destruction of objects that are owned by other objects. You can only set the owner once, multiple attempts will produce a warning. The lifetime of the specified owner object is not linked to this joint i.e. this joint will still be owned by the owner object, even if it is destroyed. It is also valid to not specify an owner object (NULL) to simply gain an owner key however it can be useful, if simply for debugging purposes and discovery, to know which object is the owner. |
| [SetOwnerUserData](LowLevelPhysics2D.PhysicsHingeJoint.SetOwnerUserData.md) | Set PhysicsUserData that can be used for any purpose, typically by the owner only. |
| [WakeBodies](LowLevelPhysics2D.PhysicsHingeJoint.WakeBodies.md) | Wake the pair of bodies the joint is constraining. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](LowLevelPhysics2D.PhysicsHingeJoint.Create.md) | Create a PhysicsHingeJoint in the specified world. |
| [DestroyBatch](LowLevelPhysics2D.PhysicsHingeJoint.DestroyBatch.md) | Destroy a batch of joints. Owned joints will produce a warning and will not be destroyed (see PhysicsJoint.SetOwner). Any invalid joints will be ignored. |

### Operators

| Operator | Description |
| --- | --- |
| [PhysicsHingeJoint](LowLevelPhysics2D.PhysicsHingeJoint-operator_PhysicsJoint.md) | Cast to a PhysicsHingeJoint from the base PhysicsJoint. The provided joint must be a joint type of PhysicsJoint.JointType.HingeJoint. |
| [PhysicsJoint](LowLevelPhysics2D.PhysicsHingeJoint-operator_PhysicsHingeJoint.md) | Cast to the base PhysicsJoint. |
