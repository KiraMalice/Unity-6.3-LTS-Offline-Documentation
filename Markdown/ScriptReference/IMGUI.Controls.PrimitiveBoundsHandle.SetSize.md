---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.PrimitiveBoundsHandle.SetSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.PrimitiveBoundsHandle.SetSize.html"
source_sha256: 86ea19e212f13d8b4d2b429a130187eac00031fd588c00832781a0032dc40a8a
---

# [PrimitiveBoundsHandle](IMGUI.Controls.PrimitiveBoundsHandle.md).SetSize

## Declaration

```csharp
protected void SetSize(Vector3 size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| size | A [Vector3](Vector3.md) specifying how large the bounding volume is along all of its axes. |

### Description

Sets the current size of the bounding volume for this instance.

A negative value along any axis of the specified [Vector3](Vector3.md) will automatically be converted into a positive value. Disabled axes will automatically be converted to `0`.  
  
Additional resources: [axes](IMGUI.Controls.PrimitiveBoundsHandle-axes.md).
