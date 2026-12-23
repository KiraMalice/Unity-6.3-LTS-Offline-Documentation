---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CameraProjectionCache.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CameraProjectionCache.html"
source_sha256: 044c0a5bf2408399868d2e251dea998ec72437311297014ffdb54f89aa6a176d
---

# CameraProjectionCache

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Project points from world to screen space.

Projection from world to screen space depends on internal camera matrices that Unity must recalculate whenever they are accessed. When accessed in a loop where the camera state does not change, these calculations are not necessary, which results in significant performance improvements.

### Constructors

| Constructor | Description |
| --- | --- |
| [CameraProjectionCache](CameraProjectionCache-ctor.md) | Creates a CameraProjectionCache with the camera's current state. |

### Public Methods

| Method | Description |
| --- | --- |
| [GUIToScreenPoint](CameraProjectionCache.GUIToScreenPoint.md) | Converts a point from GUI position to screen space relative to the cached camera viewport. |
| [ScreenToGUIPoint](CameraProjectionCache.ScreenToGUIPoint.md) | Converts a point from screen space to GUI position relative to the viewport at the time the CameraProjectionCache was created. |
| [WorldToGUIPoint](CameraProjectionCache.WorldToGUIPoint.md) | Converts a world space point to a 2D GUI position. |
| [WorldToScreenPoint](CameraProjectionCache.WorldToScreenPoint.md) | Transforms position from world space into screen space using the cached camera projection and viewport. |
