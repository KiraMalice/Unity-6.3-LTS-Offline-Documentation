---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CameraProjectionCache.WorldToGUIPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CameraProjectionCache.WorldToGUIPoint.html"
source_sha256: 7e48fa294d47142b22b6806c9051d95cbdb8c78449ca2ad54396d9eada99884f
---

# [CameraProjectionCache](CameraProjectionCache.md).WorldToGUIPoint

## Declaration

```csharp
public Vector2 WorldToGUIPoint(Vector3 worldPoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| worldPoint | A point in world space. |

### Returns

**Vector2**
A point in GUI space.

### Description

Converts a world space point to a 2D GUI position.

Uses the cached camera matrices and viewport to calculate the projection.  
  
See also [HandleUtility.WorldToGUIPoint](HandleUtility.WorldToGUIPoint.md).
