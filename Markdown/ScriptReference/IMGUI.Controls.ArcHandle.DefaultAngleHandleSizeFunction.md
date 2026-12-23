---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.ArcHandle.DefaultAngleHandleSizeFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.ArcHandle.DefaultAngleHandleSizeFunction.html"
source_sha256: beed638f0c188bed9b03c82e67d7ab16fa2632f749829c9c3d93ac809ffaa966
---

# [ArcHandle](IMGUI.Controls.ArcHandle.md).DefaultAngleHandleSizeFunction

## Declaration

```csharp
public static float DefaultAngleHandleSizeFunction(Vector3 position);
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

This method is the default value assigned to [angleHandleSizeFunction](IMGUI.Controls.ArcHandle-angleHandleSizeFunction.md) for new [ArcHandle](IMGUI.Controls.ArcHandle.md) instances, and is not intended to be called on its own.
