---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.ClearCamera.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.ClearCamera.html"
source_sha256: 3d678f8aaa12422195acd4b386b83171ca0fd6ee75d0de1344551a953eedaa0b
---

# [Handles](Handles.md).ClearCamera

## Declaration

```csharp
public static void ClearCamera(Rect position,
Camera camera);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Where in the Scene to clear. |
| camera | The camera to clear. |

### Description

Clears the camera.

The camera used by the Handle class is cleared before being used. This may happen, for example, before `DrawCamera` is used.
