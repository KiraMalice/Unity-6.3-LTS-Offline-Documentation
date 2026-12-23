---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Display.SetParams.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Display.SetParams.html"
source_sha256: 1007c1bdb42d4e5fa57e62831e55617aacae9c19be352d338655b4723c3fb5e0
---

# [Display](Display.md).SetParams

## Declaration

```csharp
public void SetParams(int width,
int height,
int x,
int y);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | Windows/macOS platforms only. The width of the window. |
| height | Windows/macOS platforms only. The height of the window. |
| x | Windows/macOS platforms only. The x position of the window. |
| y | Windows/macOS platforms only. The y position of the window. |

### Description

Windows platforms only. Sets rendering size and position on screen.

To change the size and position of primary display you must also activate it by calling `Display.displays[0].Activate(0, 0, 0)`.
