---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.PrimitiveBoundsHandle.DefaultMidpointHandleSizeFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.PrimitiveBoundsHandle.DefaultMidpointHandleSizeFunction.html"
source_sha256: 7b5df4a556cc6d3d45b1cb30674bb7a631118bfcafd057c90c1396809977bfee
---

# [PrimitiveBoundsHandle](IMGUI.Controls.PrimitiveBoundsHandle.md).DefaultMidpointHandleSizeFunction

## Declaration

```csharp
public static float DefaultMidpointHandleSizeFunction(Vector3 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The current position of the handle in the space of [Handles.matrix](Handles-matrix.md). |

### Returns

**float**
The size to use for a handle at the specified position.

### Description

A [SizeFunction](Handles.SizeFunction.md) that returns a fixed screen-space size.

This method is the default value assigned to [midpointHandleSizeFunction](IMGUI.Controls.PrimitiveBoundsHandle-midpointHandleSizeFunction.md) for new [PrimitiveBoundsHandle](IMGUI.Controls.PrimitiveBoundsHandle.md) instances, and is not intended to be called on its own.
