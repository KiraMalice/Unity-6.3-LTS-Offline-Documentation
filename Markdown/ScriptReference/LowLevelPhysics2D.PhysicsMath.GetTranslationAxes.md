---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMath.GetTranslationAxes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMath.GetTranslationAxes.html"
source_sha256: cf02dc8f6084c053297d7745bd370ce53a74c5f12b6995a9a35974d90961e684
---

# [PhysicsMath](LowLevelPhysics2D.PhysicsMath.md).GetTranslationAxes

## Declaration

```csharp
public static Vector3 GetTranslationAxes(LowLevelPhysics2D.PhysicsWorld.TransformPlane transformPlane);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transformPlane | The transform plane to use. |

### Returns

**Vector3**
The used translation axes. 0 indicates an axis is ignored whereas 1 indicates the axis is used.

### Description

Get the used translation axes, given the specified transform plane.
This is the inverse of [PhysicsMath.GetTranslationIgnoredAxes](LowLevelPhysics2D.PhysicsMath.GetTranslationIgnoredAxes.md).
