---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.CapsuleBoundsHandle-height.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.CapsuleBoundsHandle-height.html"
source_sha256: 131279819a72396cb35102ba307823e6f40a0c3ac35b2b19bf7cd73d2e6a751c
---

# [CapsuleBoundsHandle](IMGUI.Controls.CapsuleBoundsHandle.md).height

## Declaration

```csharp
public float height;
```

### Description

Returns or specifies the height of the capsule bounding volume.

Negative values are automatically converted into positive values. If [heightAxis](IMGUI.Controls.CapsuleBoundsHandle-heightAxis.md) is disabled, the value is automatically converted to `0`. This value is always at least twice the [radius](IMGUI.Controls.CapsuleBoundsHandle-radius.md).  
  
Additional resources: [heightAxis](IMGUI.Controls.CapsuleBoundsHandle-heightAxis.md), [PrimitiveBoundsHandle.axes](IMGUI.Controls.PrimitiveBoundsHandle-axes.md).
