---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMath.GetTranslationIgnoredAxis.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMath.GetTranslationIgnoredAxis.html"
source_sha256: c4878e7be40603129e4a1b18be10ee859c646043122b906063677f05549c5edc
---

# [PhysicsMath](LowLevelPhysics2D.PhysicsMath.md).GetTranslationIgnoredAxis

## Declaration

```csharp
public static float GetTranslationIgnoredAxis(Vector3 position,
LowLevelPhysics2D.PhysicsWorld.TransformPlane transformPlane);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position to extra the axis from. |
| transformPlane | The transform plane to use. |

### Returns

**float**
The ignored translation axis value.

### Description

Get the ignored translation axis, given the specified transform plane.
