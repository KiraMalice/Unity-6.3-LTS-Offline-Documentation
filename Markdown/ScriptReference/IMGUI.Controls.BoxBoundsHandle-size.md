---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.BoxBoundsHandle-size.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.BoxBoundsHandle-size.html"
source_sha256: 874521590f55c947fab590da5d4b37c7cc01fadc780ee9c0355516224bcfad2b
---

# [BoxBoundsHandle](IMGUI.Controls.BoxBoundsHandle.md).size

## Declaration

```csharp
public Vector3 size;
```

### Description

Returns or specifies the size of the bounding box.

Negative values along any axis of the specified [Vector3](Vector3.md) are automatically converted into a positive value. Disabled axes are automatically converted to `0`.  
  
Additional resources: [PrimitiveBoundsHandle.axes](IMGUI.Controls.PrimitiveBoundsHandle-axes.md).
