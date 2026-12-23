---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMath.GetTranslationIgnoredAxes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMath.GetTranslationIgnoredAxes.html"
source_sha256: 32d90314df001f9520885335afb4df61ef3a2b8d9dbfa0418def30c80647cf74
---

# [PhysicsMath](LowLevelPhysics2D.PhysicsMath.md).GetTranslationIgnoredAxes

## Declaration

```csharp
public static Vector3 GetTranslationIgnoredAxes(LowLevelPhysics2D.PhysicsWorld.TransformPlane transformPlane);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transformPlane | The transform plane to use. |

### Returns

**Vector3**
The ignored translation axes. 0 indicates an axis is used whereas 1 indicates the axis is ignored.

### Description

Get the ignored translation axes, given the specified transform plane.
This is the inverse of [PhysicsMath.GetTranslationAxes](LowLevelPhysics2D.PhysicsMath.GetTranslationAxes.md).
