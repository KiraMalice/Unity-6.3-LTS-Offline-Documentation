---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.BatchForce.ApplyForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.BatchForce.ApplyForce.html"
source_sha256: 067c352a6f2ce359f7b43643bb32fe19532e15c2e5654a44c93e92b9e9822796
---

# [PhysicsBody.BatchForce](LowLevelPhysics2D.PhysicsBody.BatchForce.md).ApplyForce

## Declaration

```csharp
public void ApplyForce(Vector2 force,
Vector2 point,
bool wake);
```

### Parameters

| Parameter | Description |
| --- | --- |
| force | The world force vector, usually in newtons (N) |
| point | The world position of the point of application. |
| wake | Should the body be woken up. |

### Description

Apply a force at a world point.
If the force is not applied at the center of mass, it will generate a torque and affect the angular velocity.
[PhysicsBody.ApplyForce](LowLevelPhysics2D.PhysicsBody.ApplyForce.md).
