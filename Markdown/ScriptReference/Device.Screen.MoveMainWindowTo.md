---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Device.Screen.MoveMainWindowTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Device.Screen.MoveMainWindowTo.html"
source_sha256: de01fe1f193fea9e07b0c3995d4f15cd196ac6c22b5dc58c20c7729acbecfafb
---

# [Screen](Device.Screen.md).MoveMainWindowTo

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

The Device Simulator doesn't simulate this method.
