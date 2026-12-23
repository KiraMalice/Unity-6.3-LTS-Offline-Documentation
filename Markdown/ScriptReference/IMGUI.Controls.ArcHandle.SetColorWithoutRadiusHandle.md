---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.ArcHandle.SetColorWithoutRadiusHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.ArcHandle.SetColorWithoutRadiusHandle.html"
source_sha256: fb8c0cfdb1b7bc4763c5f25f3e77f0847c29bbdae7104bd2b5149e731a1bce77
---

# [ArcHandle](IMGUI.Controls.ArcHandle.md).SetColorWithoutRadiusHandle

## Declaration

```csharp
public void SetColorWithoutRadiusHandle(Color color,
float fillColorAlpha);
```

### Parameters

| Parameter | Description |
| --- | --- |
| color | The color to use for the angle control handle and the fill shape. |
| fillColorAlpha | The alpha value to use for [fillColor](IMGUI.Controls.ArcHandle-fillColor.md). |

### Description

Sets [angleHandleColor](IMGUI.Controls.ArcHandle-angleHandleColor.md), [wireframeColor](IMGUI.Controls.ArcHandle-wireframeColor.md), and [fillColor](IMGUI.Controls.ArcHandle-fillColor.md) to the same value, where [fillColor](IMGUI.Controls.ArcHandle-fillColor.md) will have the specified alpha value. [radiusHandleColor](IMGUI.Controls.ArcHandle-radiusHandleColor.md) will be set to [Color.clear](Color-clear.md) and the radius handle will be disabled.

Additional resources: [angleHandleColor](IMGUI.Controls.ArcHandle-angleHandleColor.md), [radiusHandleColor](IMGUI.Controls.ArcHandle-radiusHandleColor.md), [wireframeColor](IMGUI.Controls.ArcHandle-wireframeColor.md), [fillColor](IMGUI.Controls.ArcHandle-fillColor.md).
