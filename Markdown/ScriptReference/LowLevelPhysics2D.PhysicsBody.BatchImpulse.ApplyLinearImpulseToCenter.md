---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.BatchImpulse.ApplyLinearImpulseToCenter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.BatchImpulse.ApplyLinearImpulseToCenter.html"
source_sha256: c662f76a98311a0e07a695351b6c8ed5e2e3e4d7f8a271da12491eed5cef7bb8
---

# [PhysicsBody.BatchImpulse](LowLevelPhysics2D.PhysicsBody.BatchImpulse.md).ApplyLinearImpulseToCenter

## Declaration

```csharp
public void ApplyLinearImpulseToCenter(Vector2 impulse,
bool wake);
```

### Parameters

| Parameter | Description |
| --- | --- |
| impulse | The world impulse vector, usually in N"s or kg"m/s. |
| wake | Should the body be woken up. |

### Description

Apply an impulse to the center of mass.
This immediately modifies the velocity.
This should be used for one-shot impulses.
If you need a steady force, use a force instead, which will work better with the sub-stepping solver.
[PhysicsBody.ApplyLinearImpulseToCenter](LowLevelPhysics2D.PhysicsBody.ApplyLinearImpulseToCenter.md).
