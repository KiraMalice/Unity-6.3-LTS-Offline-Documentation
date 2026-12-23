---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CameraProjectionCache.GUIToScreenPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CameraProjectionCache.GUIToScreenPoint.html"
source_sha256: 52cf7ff093d9cf75f7e64b99e749e49670d209d6044dc48dc2de82119b16c9e0
---

# [CameraProjectionCache](CameraProjectionCache.md).GUIToScreenPoint

## Declaration

```csharp
public Vector2 GUIToScreenPoint(Vector2 guiPoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| guiPoint | A point in GUI space to convert to screen space. |

### Returns

**Vector2**
`guiPoint` in screen space relative to the cached camera viewport.

### Description

Converts a point from GUI position to screen space relative to the cached camera viewport.

See also [GUIUtility.ScreenToGUIPoint](GUIUtility.ScreenToGUIPoint.md), [GUIUtility.GUIToScreenPoint](GUIUtility.GUIToScreenPoint.md).
