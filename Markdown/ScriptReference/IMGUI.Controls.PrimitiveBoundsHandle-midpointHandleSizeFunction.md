---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.PrimitiveBoundsHandle-midpointHandleSizeFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.PrimitiveBoundsHandle-midpointHandleSizeFunction.html"
source_sha256: 47535c07e7c6a1fb0034d7e49b6dc45d5640cee6d8a4584c780b5e089fa34ad9
---

# [PrimitiveBoundsHandle](IMGUI.Controls.PrimitiveBoundsHandle.md).midpointHandleSizeFunction

## Declaration

```csharp
public Handles.SizeFunction midpointHandleSizeFunction;
```

### Description

The [SizeFunction](Handles.SizeFunction.md) to specify how large the midpoint control handles should be.

Defaults to [DefaultMidpointHandleSizeFunction](IMGUI.Controls.PrimitiveBoundsHandle.DefaultMidpointHandleSizeFunction.md) for new instances of [PrimitiveBoundsHandle](IMGUI.Controls.PrimitiveBoundsHandle.md). The midpoint handle will be drawn with a size of `0` if a value of `null` is assigned.  
  
Additional resources: [midpointHandleDrawFunction](IMGUI.Controls.PrimitiveBoundsHandle-midpointHandleDrawFunction.md).
