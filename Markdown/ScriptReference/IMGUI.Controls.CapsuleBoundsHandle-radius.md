---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.CapsuleBoundsHandle-radius.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.CapsuleBoundsHandle-radius.html"
source_sha256: b26927fc1c86cd79ff0b3af2230ff8a7c8fee2521ae31495e0cf4982d713a1f7
---

# [CapsuleBoundsHandle](IMGUI.Controls.CapsuleBoundsHandle.md).radius

## Declaration

```csharp
public float radius;
```

### Description

Returns or specifies the radius of the capsule bounding volume.

A negative value will automatically be converted into a positive value. If only a single radius axis is enabled, the value will automatically be converted to `0`. This value can never exceed half the [height](IMGUI.Controls.CapsuleBoundsHandle-height.md).  
  
Additional resources: [PrimitiveBoundsHandle.axes](IMGUI.Controls.PrimitiveBoundsHandle-axes.md).
