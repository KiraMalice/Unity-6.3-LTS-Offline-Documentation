---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsRotate.GetRelativeAngle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsRotate.GetRelativeAngle.html"
source_sha256: 7d4f92e483222619ba5b2b56907f3d7c799bf88304ffaf53cf7264ba9c408ff0
---

# [PhysicsRotate](LowLevelPhysics2D.PhysicsRotate.md).GetRelativeAngle

## Declaration

```csharp
public float GetRelativeAngle(LowLevelPhysics2D.PhysicsRotate rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rotation | The rotation to calculate the relative angle against. |

### Returns

**float**
The relative angle, in radians.

### Description

Get the relative angle between this rotation and the specified rotation.
The limits of this are +/- [PhysicsMath.PI](LowLevelPhysics2D.PhysicsMath.PI.md).
