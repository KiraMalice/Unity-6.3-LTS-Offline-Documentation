---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.ApplyLinearImpulseToCenter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.ApplyLinearImpulseToCenter.html"
source_sha256: db02c3dada3df9d0fd67537e1b40a0a8c301a7895cc71f98ca429734179b7369
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).ApplyLinearImpulseToCenter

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
