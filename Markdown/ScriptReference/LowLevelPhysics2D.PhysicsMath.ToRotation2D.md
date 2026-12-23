---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMath.ToRotation2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMath.ToRotation2D.html"
source_sha256: 781ba56f64e4bba9a7bcff93f7c5960027670c52e0528468b3e485ce7490acda
---

# [PhysicsMath](LowLevelPhysics2D.PhysicsMath.md).ToRotation2D

## Declaration

```csharp
public static float ToRotation2D(Quaternion quaternion,
LowLevelPhysics2D.PhysicsWorld.TransformPlane transformPlane);
```

### Parameters

| Parameter | Description |
| --- | --- |
| quaternion | The 3D rotation to transform. |
| transformPlane | The transform plane to use. |

### Returns

**float**
The transformed rotation in radians.

### Description

Transform a 3D rotation into a 2D angle using the selected transform plane.
