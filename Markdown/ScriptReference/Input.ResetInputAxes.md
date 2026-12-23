---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input.ResetInputAxes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input.ResetInputAxes.html"
source_sha256: 11f161d7fcc9aa2802096774acee9fc1f49a9ba7faf314dac863471822769e02
---

# [Input](Input.md).ResetInputAxes

## Declaration

```csharp
public static void ResetInputAxes();
```

### Description

Resets all input. After ResetInputAxes all axes return to 0 and all buttons return to 0 for one frame.

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
This can be useful when respawning the player and you don't want any input from keys that might still be held down.
