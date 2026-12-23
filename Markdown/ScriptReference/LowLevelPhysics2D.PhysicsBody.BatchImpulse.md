---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.BatchImpulse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.BatchImpulse.html"
source_sha256: 9e8407868613fd2babb748be0800d39df2f4e98a9b0c40fd1c4d2551185d4033
---

# BatchImpulse

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A batch item used to apply an impulse to a [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).

### Properties

| Property | Description |
| --- | --- |
| [physicsBody](LowLevelPhysics2D.PhysicsBody.BatchImpulse-physicsBody.md) | The PhysicsBody to write to. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsBody.BatchImpulse](LowLevelPhysics2D.PhysicsBody.BatchImpulse-ctor.md) | Create a default batch impulse, assigning the PhysicsBody. |

### Public Methods

| Method | Description |
| --- | --- |
| [ApplyAngularImpulse](LowLevelPhysics2D.PhysicsBody.BatchImpulse.ApplyAngularImpulse.md) | Apply an angular impulse. This should be used for one-shot impulses. If you need a steady torque, use a torque instead, which will work better with the sub-stepping solver. PhysicsBody.ApplyAngularImpulse. |
| [ApplyLinearImpulse](LowLevelPhysics2D.PhysicsBody.BatchImpulse.ApplyLinearImpulse.md) | Apply an impulse at a point. This immediately modifies the velocity and also modifies the angular velocity if the point of application is not at the center of mass. This should be used for one-shot impulses. If you need a steady force, use a force instead, which will work better with the sub-stepping solver. PhysicsBody.ApplyLinearImpulse. |
| [ApplyLinearImpulseToCenter](LowLevelPhysics2D.PhysicsBody.BatchImpulse.ApplyLinearImpulseToCenter.md) | Apply an impulse to the center of mass. This immediately modifies the velocity. This should be used for one-shot impulses. If you need a steady force, use a force instead, which will work better with the sub-stepping solver. PhysicsBody.ApplyLinearImpulseToCenter. |
