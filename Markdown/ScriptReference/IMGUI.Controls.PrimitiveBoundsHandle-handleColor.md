---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.PrimitiveBoundsHandle-handleColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.PrimitiveBoundsHandle-handleColor.html"
source_sha256: eef74e94f4baa89a17ee3570afead6a0e7ffe88a5fe83c3396bbcd86ac3fc114
---

# [PrimitiveBoundsHandle](IMGUI.Controls.PrimitiveBoundsHandle.md).handleColor

## Declaration

```csharp
public Color handleColor;
```

### Description

Returns or specifies the color of the control handles.

This value is multiplied with the value of [Handles.color](Handles-color.md) at the time [DrawHandle](IMGUI.Controls.PrimitiveBoundsHandle.DrawHandle.md) is called. If [Color.a](Color-a.md) is `0` then the control handles are disabled.  
  
Additional resources: [midpointHandleDrawFunction](IMGUI.Controls.PrimitiveBoundsHandle-midpointHandleDrawFunction.md), [SetColor](IMGUI.Controls.PrimitiveBoundsHandle.SetColor.md).
