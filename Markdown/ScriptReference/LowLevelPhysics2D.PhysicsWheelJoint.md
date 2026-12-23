---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWheelJoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWheelJoint.html"
source_sha256: d4dcd15b37b987d37711367fba48f12a932bf41d95e5dda82ccf1eb88e114a04
---

# PhysicsWheelJoint

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A joint that requires defining a line of motion using an axis and an anchor point.
The joint translation is zero when the local anchors coincide in world space.
The joint uses local anchors so that the initial configuration can violate the constraint slightly.

### Properties

| Property | Description |
| --- | --- |
| [bodyA](LowLevelPhysics2D.PhysicsWheelJoint-bodyA.md) | The first body the joint constrains. |
| [bodyB](LowLevelPhysics2D.PhysicsWheelJoint-bodyB.md) | The second body the joint constrains. |
| [callbackTarget](LowLevelPhysics2D.PhysicsWheelJoint-callbackTarget.md) | Get/Set the System.Object that event callbacks for this joint will be sent to. Care should be taken with any System.Object assigned as a callback target that isn't a UnityEngine.Object as this assignment will not in itself keep the object alive and can be garbage collected. To avoid this, you should have at least a single reference to the object in your code. This includes the following events: - A JointThresholdEvent with call IJointThresholdCallback. |
| [collideConnected](LowLevelPhysics2D.PhysicsWheelJoint-collideConnected.md) | Whether the shapes on the pair of bodies can come into contact. |
| [currentAngularSeparationError](LowLevelPhysics2D.PhysicsWheelJoint-currentAngularSeparationError.md) | Get the current angular separation error for this joint, in degrees. This does not consider admissible movement. |
| [currentConstraintForce](LowLevelPhysics2D.PhysicsWheelJoint-currentConstraintForce.md) | Get the current constraint force used by the joint, usually in newtons. |
| [currentConstraintTorque](LowLevelPhysics2D.PhysicsWheelJoint-currentConstraintTorque.md) | Get the current constraint torque used by the joint, usually in newton-meters. |
| [currentLinearSeparationError](LowLevelPhysics2D.PhysicsWheelJoint-currentLinearSeparationError.md) | Get the current linear separation error for this joint, usually in meters. This does not consider admissible movement. |
| [currentMotorTorque](LowLevelPhysics2D.PhysicsWheelJoint-currentMotorTorque.md) | Get the current motor torque, usually in newton-meters. |
| [drawScale](LowLevelPhysics2D.PhysicsWheelJoint-drawScale.md) | Controls the scaling of the joint drawing. |
| [enableLimit](LowLevelPhysics2D.PhysicsWheelJoint-enableLimit.md) | Enable/disable the joint limit. |
| [enableMotor](LowLevelPhysics2D.PhysicsWheelJoint-enableMotor.md) | Enable/Disable the joint motor. |
| [enableSpring](LowLevelPhysics2D.PhysicsWheelJoint-enableSpring.md) | Enable/Disable a spring along the joint axis. |
| [forceThreshold](LowLevelPhysics2D.PhysicsWheelJoint-forceThreshold.md) | The force threshold beyond which a joint event will be produced. |
| [isOwned](LowLevelPhysics2D.PhysicsWheelJoint-isOwned.md) | Get if the joint is owned. See PhysicsJoint.SetOwner. |
| [isValid](LowLevelPhysics2D.PhysicsWheelJoint-isValid.md) | Checks if the joint is valid. |
| [jointType](LowLevelPhysics2D.PhysicsWheelJoint-jointType.md) | Gets the joint type. See JointType. |
| [localAnchorA](LowLevelPhysics2D.PhysicsWheelJoint-localAnchorA.md) | The local anchor frame constraint relative to bodyA's origin. |
| [localAnchorB](LowLevelPhysics2D.PhysicsWheelJoint-localAnchorB.md) | The local anchor frame constraint relative to bodyB's origin. |
| [lowerTranslationLimit](LowLevelPhysics2D.PhysicsWheelJoint-lowerTranslationLimit.md) | Get/Set the lower translation limit. |
| [maxMotorTorque](LowLevelPhysics2D.PhysicsWheelJoint-maxMotorTorque.md) | The maximum torque the motor can apply, usually in newton-meters. |
| [motorSpeed](LowLevelPhysics2D.PhysicsWheelJoint-motorSpeed.md) | The desired motor speed, usually in degrees per second. |
| [ownerUserData](LowLevelPhysics2D.PhysicsWheelJoint-ownerUserData.md) | Get PhysicsUserData that can be used for any purpose, typically by the owner only. |
| [springDamping](LowLevelPhysics2D.PhysicsWheelJoint-springDamping.md) | The spring damping, non-dimensional. |
| [springFrequency](LowLevelPhysics2D.PhysicsWheelJoint-springFrequency.md) | The spring stiffness, in cycles per second. |
| [torqueThreshold](LowLevelPhysics2D.PhysicsWheelJoint-torqueThreshold.md) | The torque threshold beyond which a joint event will be produced. |
| [tuningDamping](LowLevelPhysics2D.PhysicsWheelJoint-tuningDamping.md) | Controls the joint stiffness damping, non-dimensional. Use 1 for critical damping. |
| [tuningFrequency](LowLevelPhysics2D.PhysicsWheelJoint-tuningFrequency.md) | Controls the joint stiffness frequency, in cycles per second. |
| [upperTranslationLimit](LowLevelPhysics2D.PhysicsWheelJoint-upperTranslationLimit.md) | Get/Set the upper translation limit. |
| [userData](LowLevelPhysics2D.PhysicsWheelJoint-userData.md) | Get/Set PhysicsUserData that can be used for any purpose. The physics system doesn't use this data, it is entirely for custom use. |
| [world](LowLevelPhysics2D.PhysicsWheelJoint-world.md) | Get the world the body is attached to. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsWheelJoint](LowLevelPhysics2D.PhysicsWheelJoint-ctor.md) | Create a PhysicsWheelJoint from the specified base joint. The provided joint must be a joint type of PhysicsJoint.JointType.WheelJoint. |

### Public Methods

| Method | Description |
| --- | --- |
| [Destroy](LowLevelPhysics2D.PhysicsWheelJoint.Destroy.md) | Destroy the joint. If the object is owned with PhysicsJoint.SetOwner then you must provide the owner key it returned. Failing to do so will return a warning and the joint will not be destroyed. |
| [Draw](LowLevelPhysics2D.PhysicsWheelJoint.Draw.md) | Draw a PhysicsJoint that visually represents its current state in the world. This is only used in the Unity Editor or in a Development Player. |
| [GetOwner](LowLevelPhysics2D.PhysicsWheelJoint.GetOwner.md) | Get the owner object associated with this joint as specified using PhysicsJoint.SetOwner. |
| [SetOwner](LowLevelPhysics2D.PhysicsWheelJoint.SetOwner.md) | Set the (optional) owner object associated with this joint and return an owner key that must be specified when destroying the joint with PhysicsJoint.Destroy. The physics system provides access to all objects, including the ability to destroy them so this feature can be used to stop accidental destruction of objects that are owned by other objects. You can only set the owner once, multiple attempts will produce a warning. The lifetime of the specified owner object is not linked to this joint i.e. this joint will still be owned by the owner object, even if it is destroyed. It is also valid to not specify an owner object (NULL) to simply gain an owner key however it can be useful, if simply for debugging purposes and discovery, to know which object is the owner. |
| [SetOwnerUserData](LowLevelPhysics2D.PhysicsWheelJoint.SetOwnerUserData.md) | Set PhysicsUserData that can be used for any purpose, typically by the owner only. |
| [WakeBodies](LowLevelPhysics2D.PhysicsWheelJoint.WakeBodies.md) | Wake the pair of bodies the joint is constraining. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](LowLevelPhysics2D.PhysicsWheelJoint.Create.md) | Create a PhysicsWheelJoint in the specified world. |
| [DestroyBatch](LowLevelPhysics2D.PhysicsWheelJoint.DestroyBatch.md) | Destroy a batch of joints. Owned joints will produce a warning and will not be destroyed (see PhysicsJoint.SetOwner). Any invalid joints will be ignored. |

### Operators

| Operator | Description |
| --- | --- |
| [PhysicsJoint](LowLevelPhysics2D.PhysicsWheelJoint-operator_PhysicsWheelJoint.md) | Cast to the base PhysicsJoint. |
| [PhysicsWheelJoint](LowLevelPhysics2D.PhysicsWheelJoint-operator_PhysicsJoint.md) | Cast to a PhysicsWheelJoint from the base PhysicsJoint. The provided joint must be a joint type of PhysicsJoint.JointType.WheelJoint. |
