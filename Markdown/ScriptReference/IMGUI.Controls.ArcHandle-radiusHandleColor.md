---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.ArcHandle-radiusHandleColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.ArcHandle-radiusHandleColor.html"
source_sha256: 59fbe03cb13e2f2a7a0d821687b5d8ebf7481f0c3c4f1211f06fa3cb3307fe49
---

# [ArcHandle](IMGUI.Controls.ArcHandle.md).radiusHandleColor

## Declaration

```csharp
public Color radiusHandleColor;
```

### Description

Returns or specifies the color of the radius control handle.

This value is multiplied with the value of [Handles.color](Handles-color.md) at the time [DrawHandle](IMGUI.Controls.ArcHandle.DrawHandle.md) is called. If [Color.a](Color-a.md) is `0` then the radius handle is disabled. This property is [Color.clear](Color-clear.md) by default.  
  
Additional resources: [radiusHandleDrawFunction](IMGUI.Controls.ArcHandle-radiusHandleDrawFunction.md), [SetColorWithoutRadiusHandle](IMGUI.Controls.ArcHandle.SetColorWithoutRadiusHandle.md), [SetColorWithRadiusHandle](IMGUI.Controls.ArcHandle.SetColorWithRadiusHandle.md).
