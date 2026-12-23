---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CameraProjectionCache.ScreenToGUIPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CameraProjectionCache.ScreenToGUIPoint.html"
source_sha256: c749796fec0206c11300955f035591c8e6ea900eee4e54f7db0ca9f895d8ffa0
---

# [CameraProjectionCache](CameraProjectionCache.md).ScreenToGUIPoint

## Declaration

```csharp
public Vector2 ScreenToGUIPoint(Vector2 screenPoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| screenPoint | A point in screen space. |

### Returns

**Vector2**
`screenPoint` converted to GUI space relative to the cached camera viewport.

### Description

Converts a point from screen space to GUI position relative to the viewport at the time the [CameraProjectionCache](CameraProjectionCache.md) was created.

The screen space y coordinate varies from zero at the top edge of the window to a maximum at the bottom edge of the window.
