---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Screen.MoveMainWindowTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Screen.MoveMainWindowTo.html"
source_sha256: 540a51ba13565aa61ddf20583e0ecb891543ef71bdb18515099f79a09e9b172b
---

# [Screen](Screen.md).MoveMainWindowTo

## Declaration

```csharp
public static AsyncOperation MoveMainWindowTo(ref DisplayInfo display,
Vector2Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| display | The target display where the window should move to. |
| position | The position the window moves to. Relative to the top left corner of the specified display in pixels. |

### Returns

**AsyncOperation**
Returns AsyncOperation that represents moving the window.

### Description

Moves the main window to the specified position relative to the top left corner of the specified display. Position value is represented in pixels. Moving the window is an asynchronous operation, which can take multiple frames.

Window movement adheres to the current fullscreen mode. If the current fullscreen mode is set to fullscreen, then Unity snaps the position to the top left corner of the display and resizes it to fit.  
  
This API is only supported on Linux, macOS and Windows Standalone.
