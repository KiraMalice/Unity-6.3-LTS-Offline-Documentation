---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.ArcHandle-angleHandleColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.ArcHandle-angleHandleColor.html"
source_sha256: 6c821b52312899a034875997cc5c75a3446f9940f4bca6ce4fac8400a95f220f
---

# [ArcHandle](IMGUI.Controls.ArcHandle.md).angleHandleColor

## Declaration

```csharp
public Color angleHandleColor;
```

### Description

Returns or specifies the color of the angle control handle.

This value is multiplied with the value of [Handles.color](Handles-color.md) at the time [DrawHandle](IMGUI.Controls.ArcHandle.DrawHandle.md) is called. If [Color.a](Color-a.md) is `0` then the angle handle is disabled.  
  
Additional resources: [angleHandleDrawFunction](IMGUI.Controls.ArcHandle-angleHandleDrawFunction.md), [SetColorWithoutRadiusHandle](IMGUI.Controls.ArcHandle.SetColorWithoutRadiusHandle.md), [SetColorWithRadiusHandle](IMGUI.Controls.ArcHandle.SetColorWithRadiusHandle.md).
