---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input-mousePositionDelta.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input-mousePositionDelta.html"
source_sha256: c0ef2fb9fe902a33eba24c7bd22df08d6256fa579314accc39a196a0a099688a
---

# [Input](Input.md).mousePositionDelta

## Declaration

```csharp
public static Vector3 mousePositionDelta;
```

### Description

The current mouse position delta in pixel coordinates. (Read Only).

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
[Input.mousePositionDelta](Input-mousePositionDelta.md) is a [Vector3](Vector3.md) for compatibility with functions that have [Vector3](Vector3.md) arguments. The z component of the [Vector3](Vector3.md) is always 0.  
  
Note: You should use [Input.mousePositionDelta](Input-mousePositionDelta.md) instead of [[Input.mousePosition] when [Cursor.lockState](Cursor-lockState.md) is set to [CursorLockMode.Locked](CursorLockMode.Locked.md), since when cursor is locked, the mouse position remains stationary when moving the mouse, thus only position delta gives you the information about mouse movement.
