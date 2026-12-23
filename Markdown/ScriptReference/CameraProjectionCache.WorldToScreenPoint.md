---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CameraProjectionCache.WorldToScreenPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CameraProjectionCache.WorldToScreenPoint.html"
source_sha256: 38e4989abd7a318dd75bfd113638e93edc78823dbcb6c1bb472aff7efdb7ff8a
---

# [CameraProjectionCache](CameraProjectionCache.md).WorldToScreenPoint

## Declaration

```csharp
public Vector2 WorldToScreenPoint(Vector3 worldPoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| worldPoint | A point in world space. |

### Returns

**Vector2**
The converted point in screen space.

### Description

Transforms position from world space into screen space using the cached camera projection and viewport.
