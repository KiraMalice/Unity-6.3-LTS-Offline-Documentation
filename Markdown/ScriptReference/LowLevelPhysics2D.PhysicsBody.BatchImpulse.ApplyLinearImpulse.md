---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.BatchImpulse.ApplyLinearImpulse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.BatchImpulse.ApplyLinearImpulse.html"
source_sha256: 37297593b02fedbca90693fdbd2dc3292515ac381ad07b2fddaaa8856691958a
---

# [PhysicsBody.BatchImpulse](LowLevelPhysics2D.PhysicsBody.BatchImpulse.md).ApplyLinearImpulse

## Declaration

```csharp
public void ApplyLinearImpulse(Vector2 impulse,
Vector2 point,
bool wake);
```

### Parameters

| Parameter | Description |
| --- | --- |
| impulse | The world impulse vector, usually in N"s or kg"m/s. |
| point | The world position of the point of application. |
| wake | Should the body be woken up. |

### Description

Apply an impulse at a point.
This immediately modifies the velocity and also modifies the angular velocity if the point of application is not at the center of mass.
This should be used for one-shot impulses.
If you need a steady force, use a force instead, which will work better with the sub-stepping solver.
[PhysicsBody.ApplyLinearImpulse](LowLevelPhysics2D.PhysicsBody.ApplyLinearImpulse.md).
