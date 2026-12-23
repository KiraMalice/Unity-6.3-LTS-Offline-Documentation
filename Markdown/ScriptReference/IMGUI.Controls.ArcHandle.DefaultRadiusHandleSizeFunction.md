---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.ArcHandle.DefaultRadiusHandleSizeFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.ArcHandle.DefaultRadiusHandleSizeFunction.html"
source_sha256: 9d9fec822a9c0b26e0fae0aacd26546fabb3b3d5fa03278dd8d78dc31c006681
---

# [ArcHandle](IMGUI.Controls.ArcHandle.md).DefaultRadiusHandleSizeFunction

## Declaration

```csharp
public static float DefaultRadiusHandleSizeFunction(Vector3 position);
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

This method is the default value assigned to [radiusHandleSizeFunction](IMGUI.Controls.ArcHandle-radiusHandleSizeFunction.md) for new [ArcHandle](IMGUI.Controls.ArcHandle.md) instances, and is not intended to be called on its own.
