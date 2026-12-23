---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsSliderJoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsSliderJoint.html"
source_sha256: 301696ed579cefbdd5235400b97201e85cde2db18c8bf8041e66ee2a50352c64
---

# PhysicsSliderJoint

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A joint that requires defining a line of motion defined by the local anchor A.
Body B may slide along the axis defined by the local anchor A.
Body B cannot rotate relative to body A.
The joint translation is zero when the local anchor origins coincide in world space.
The joint uses local anchors so that the initial configuration can violate the constraint slightly.

### Properties

| Property | Description |
| --- | --- |
| [bodyA](LowLevelPhysics2D.PhysicsSliderJoint-bodyA.md) | The first body the joint constrains. |
| [bodyB](LowLevelPhysics2D.PhysicsSliderJoint-bodyB.md) | The second body the joint constrains. |
| [callbackTarget](LowLevelPhysics2D.PhysicsSliderJoint-callbackTarget.md) | Get/Set the System.Object that event callbacks for this joint will be sent to. Care should be taken with any System.Object assigned as a callback target that isn't a UnityEngine.Object as this assignment will not in itself keep the object alive and can be garbage collected. To avoid this, you should have at least a single reference to the object in your code. This includes the following events: - A JointThresholdEvent with call IJointThresholdCallback. |
| [collideConnected](LowLevelPhysics2D.PhysicsSliderJoint-collideConnected.md) | Whether the shapes on the pair of bodies can come into contact. |
| [currentAngularSeparationError](LowLevelPhysics2D.PhysicsSliderJoint-currentAngularSeparationError.md) | Get the current angular separation error for this joint, in degrees. This does not consider admissible movement. |
| [currentConstraintForce](LowLevelPhysics2D.PhysicsSliderJoint-currentConstraintForce.md) | Get the current constraint force used by the joint, usually in newtons. |
| [currentConstraintTorque](LowLevelPhysics2D.PhysicsSliderJoint-currentConstraintTorque.md) | Get the current constraint torque used by the joint, usually in newton-meters. |
| [currentLinearSeparationError](LowLevelPhysics2D.PhysicsSliderJoint-currentLinearSeparationError.md) | Get the current linear separation error for this joint, usually in meters. This does not consider admissible movement. |
| [currentMotorForce](LowLevelPhysics2D.PhysicsSliderJoint-currentMotorForce.md) | Get the current motor force, usually in newtons. |
| [currentSpeed](LowLevelPhysics2D.PhysicsSliderJoint-currentSpeed.md) | Get the current joint translation speed, usually in meters per second. |
| [currentTranslation](LowLevelPhysics2D.PhysicsSliderJoint-currentTranslation.md) | Get the current joint translation, usually in meters. |
| [drawScale](LowLevelPhysics2D.PhysicsSliderJoint-drawScale.md) | Controls the scaling of the joint drawing. |
| [enableLimit](LowLevelPhysics2D.PhysicsSliderJoint-enableLimit.md) | Enable/Disable the joint translation limit. |
| [enableMotor](LowLevelPhysics2D.PhysicsSliderJoint-enableMotor.md) | Enable/Disable the joint motor. |
| [enableSpring](LowLevelPhysics2D.PhysicsSliderJoint-enableSpring.md) | Enable/Disable a spring along the slider joint axis. |
| [forceThreshold](LowLevelPhysics2D.PhysicsSliderJoint-forceThreshold.md) | The force threshold beyond which a joint event will be produced. |
| [isOwned](LowLevelPhysics2D.PhysicsSliderJoint-isOwned.md) | Get if the joint is owned. See PhysicsJoint.SetOwner. |
| [isValid](LowLevelPhysics2D.PhysicsSliderJoint-isValid.md) | Checks if the joint is valid. |
| [jointType](LowLevelPhysics2D.PhysicsSliderJoint-jointType.md) | Gets the joint type. See JointType. |
| [localAnchorA](LowLevelPhysics2D.PhysicsSliderJoint-localAnchorA.md) | The local anchor frame constraint relative to bodyA's origin. |
| [localAnchorB](LowLevelPhysics2D.PhysicsSliderJoint-localAnchorB.md) | The local anchor frame constraint relative to bodyB's origin. |
| [lowerTranslationLimit](LowLevelPhysics2D.PhysicsSliderJoint-lowerTranslationLimit.md) | Get the lower translation limit. |
| [maxMotorForce](LowLevelPhysics2D.PhysicsSliderJoint-maxMotorForce.md) | The maximum force the motor can apply, usually in newtons. |
| [motorSpeed](LowLevelPhysics2D.PhysicsSliderJoint-motorSpeed.md) | The desired motor speed, usually in meters per second. |
| [ownerUserData](LowLevelPhysics2D.PhysicsSliderJoint-ownerUserData.md) | Get PhysicsUserData that can be used for any purpose, typically by the owner only. |
| [springDamping](LowLevelPhysics2D.PhysicsSliderJoint-springDamping.md) | The spring damping, non-dimensional. |
| [springFrequency](LowLevelPhysics2D.PhysicsSliderJoint-springFrequency.md) | The spring stiffness, in cycles per second. |
| [springTargetTranslation](LowLevelPhysics2D.PhysicsSliderJoint-springTargetTranslation.md) | The spring target translation, usually in meters. The spring-damper will drive to this translation. |
| [torqueThreshold](LowLevelPhysics2D.PhysicsSliderJoint-torqueThreshold.md) | The torque threshold beyond which a joint event will be produced. |
| [tuningDamping](LowLevelPhysics2D.PhysicsSliderJoint-tuningDamping.md) | Controls the joint stiffness damping, non-dimensional. Use 1 for critical damping. |
| [tuningFrequency](LowLevelPhysics2D.PhysicsSliderJoint-tuningFrequency.md) | Controls the joint stiffness frequency, in cycles per second. |
| [upperTranslationLimit](LowLevelPhysics2D.PhysicsSliderJoint-upperTranslationLimit.md) | Get the upper translation limit. |
| [userData](LowLevelPhysics2D.PhysicsSliderJoint-userData.md) | Get/Set PhysicsUserData that can be used for any purpose. The physics system doesn't use this data, it is entirely for custom use. |
| [world](LowLevelPhysics2D.PhysicsSliderJoint-world.md) | Get the world the body is attached to. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsSliderJoint](LowLevelPhysics2D.PhysicsSliderJoint-ctor.md) | Create a PhysicsSliderJoint from the specified base joint. The provided joint must be a joint type of PhysicsJoint.JointType.SliderJoint. |

### Public Methods

| Method | Description |
| --- | --- |
| [Destroy](LowLevelPhysics2D.PhysicsSliderJoint.Destroy.md) | Destroy the joint. If the object is owned with PhysicsJoint.SetOwner then you must provide the owner key it returned. Failing to do so will return a warning and the joint will not be destroyed. |
| [Draw](LowLevelPhysics2D.PhysicsSliderJoint.Draw.md) | Draw a PhysicsJoint that visually represents its current state in the world. This is only used in the Unity Editor or in a Development Player. |
| [GetOwner](LowLevelPhysics2D.PhysicsSliderJoint.GetOwner.md) | Get the owner object associated with this joint as specified using PhysicsJoint.SetOwner. |
| [SetOwner](LowLevelPhysics2D.PhysicsSliderJoint.SetOwner.md) | Set the (optional) owner object associated with this joint and return an owner key that must be specified when destroying the joint with PhysicsJoint.Destroy. The physics system provides access to all objects, including the ability to destroy them so this feature can be used to stop accidental destruction of objects that are owned by other objects. You can only set the owner once, multiple attempts will produce a warning. The lifetime of the specified owner object is not linked to this joint i.e. this joint will still be owned by the owner object, even if it is destroyed. It is also valid to not specify an owner object (NULL) to simply gain an owner key however it can be useful, if simply for debugging purposes and discovery, to know which object is the owner. |
| [SetOwnerUserData](LowLevelPhysics2D.PhysicsSliderJoint.SetOwnerUserData.md) | Set PhysicsUserData that can be used for any purpose, typically by the owner only. |
| [WakeBodies](LowLevelPhysics2D.PhysicsSliderJoint.WakeBodies.md) | Wake the pair of bodies the joint is constraining. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](LowLevelPhysics2D.PhysicsSliderJoint.Create.md) | Create a PhysicsSliderJoint in the specified world. |
| [DestroyBatch](LowLevelPhysics2D.PhysicsSliderJoint.DestroyBatch.md) | Destroy a batch of joints. Owned joints will produce a warning and will not be destroyed (see PhysicsJoint.SetOwner). Any invalid joints will be ignored. |

### Operators

| Operator | Description |
| --- | --- |
| [PhysicsJoint](LowLevelPhysics2D.PhysicsSliderJoint-operator_PhysicsSliderJoint.md) | Cast to the base PhysicsJoint. |
| [PhysicsSliderJoint](LowLevelPhysics2D.PhysicsSliderJoint-operator_PhysicsJoint.md) | Cast to a PhysicsSliderJoint from the base PhysicsJoint. The provided joint must be a joint type of PhysicsJoint.JointType.SliderJoint. |
