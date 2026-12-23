---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input-mousePresent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input-mousePresent.html"
source_sha256: b3d5e4d329369d989a3352535fe121959a8ecf973ff9f68366ade7b7aaeeb5c1
---

# [Input](Input.md).mousePresent

## Declaration

```csharp
public static bool mousePresent;
```

### Description

Indicates if a mouse device is detected.

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
On Windows, Android and Metro platforms, this function does actual mouse presence detection, so may return true or false.
On Linux, Mac, WebGL, this function will always return true.
On iOS and console platforms, this function will always return false.
