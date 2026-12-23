---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.BatchForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.BatchForce.html"
source_sha256: 64f2ff8919c781be60ed92165f5fccec41c7e774ad82107ac3805a927fd25e1e
---

# BatchForce

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A batch item used to apply a force to a [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).

### Properties

| Property | Description |
| --- | --- |
| [physicsBody](LowLevelPhysics2D.PhysicsBody.BatchForce-physicsBody.md) | The PhysicsBody to write to. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsBody.BatchForce](LowLevelPhysics2D.PhysicsBody.BatchForce-ctor.md) | Create a default batch force, assigning the PhysicsBody. |

### Public Methods

| Method | Description |
| --- | --- |
| [ApplyForce](LowLevelPhysics2D.PhysicsBody.BatchForce.ApplyForce.md) | Apply a force at a world point. If the force is not applied at the center of mass, it will generate a torque and affect the angular velocity. PhysicsBody.ApplyForce. |
| [ApplyForceToCenter](LowLevelPhysics2D.PhysicsBody.BatchForce.ApplyForceToCenter.md) | Apply a force to the center of mass. PhysicsBody.ApplyForceToCenter. |
| [ApplyTorque](LowLevelPhysics2D.PhysicsBody.BatchForce.ApplyTorque.md) | Apply a torque. This affects the angular velocity without affecting the linear velocity. PhysicsBody.ApplyTorque. |
