---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.PrimitiveBoundsHandle.GetSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.PrimitiveBoundsHandle.GetSize.html"
source_sha256: a5fb04f3e56c2d04af63e38313a2e281318c973c824a6fb0bf021ae70e52dd38
---

# [PrimitiveBoundsHandle](IMGUI.Controls.PrimitiveBoundsHandle.md).GetSize

## Declaration

```csharp
protected Vector3 GetSize();
```

### Returns

**Vector3**
The current size of the bounding volume for this instance.

### Description

Gets the current size of the bounding volume for this instance.

All axes of the returned [Vector3](Vector3.md) will always have positive values. Any disabled axes will have a value of `0`.  
  
Additional resources: [axes](IMGUI.Controls.PrimitiveBoundsHandle-axes.md).
