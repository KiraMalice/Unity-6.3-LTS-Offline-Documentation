---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.ApplyForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.ApplyForce.html"
source_sha256: d5e2e0e41fcd7e43733232398c27e7e8018de0f8ab1646d3f1439b414dfaaece
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).ApplyForce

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
