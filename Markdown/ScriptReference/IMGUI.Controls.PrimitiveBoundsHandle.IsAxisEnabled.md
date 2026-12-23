---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.PrimitiveBoundsHandle.IsAxisEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.PrimitiveBoundsHandle.IsAxisEnabled.html"
source_sha256: 93cd685dd2e6ff9057cb91978833a2236ef899c0918bcc7d9e59923a64733f9b
---

# [PrimitiveBoundsHandle](IMGUI.Controls.PrimitiveBoundsHandle.md).IsAxisEnabled

## Declaration

```csharp
protected bool IsAxisEnabled(IMGUI.Controls.PrimitiveBoundsHandle.Axes axis);
```

## Declaration

```csharp
protected bool IsAxisEnabled(int vector3Axis);
```

### Parameters

| Parameter | Description |
| --- | --- |
| axis | An [Axes](IMGUI.Controls.PrimitiveBoundsHandle.Axes.md). |
| vector3Axis | An integer corresponding to an axis on a [Vector3](Vector3.md). For example, `0` is x, `1` is y, and `2` is z. |

### Returns

**bool**
`true` if the specified axis is enabled; otherwise, `false`.

### Description

Gets a value indicating whether the specified axis is enabled for the current instance.

Additional resources: [axes](IMGUI.Controls.PrimitiveBoundsHandle-axes.md).
