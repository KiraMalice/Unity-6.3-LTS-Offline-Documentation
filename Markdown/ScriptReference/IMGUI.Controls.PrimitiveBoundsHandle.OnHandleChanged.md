---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.PrimitiveBoundsHandle.OnHandleChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.PrimitiveBoundsHandle.OnHandleChanged.html"
source_sha256: c68ba6b5f4ead2e0a091ac2bdee74f072922f90bc89738dacf8b48a11ddd78df
---

# [PrimitiveBoundsHandle](IMGUI.Controls.PrimitiveBoundsHandle.md).OnHandleChanged

## Declaration

```csharp
protected Bounds OnHandleChanged(IMGUI.Controls.PrimitiveBoundsHandle.HandleDirection handle,
Bounds boundsOnClick,
Bounds newBounds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The handle that was dragged. |
| boundsOnClick | The raw [Bounds](Bounds.md) for this instance's volume at the time the control handle was clicked. |
| newBounds | The raw [Bounds](Bounds.md) for this instance's volume based on the updated handle position. |

### Returns

**Bounds**
The bounds that should be applied to this instance, with any necessary modifications applied.

### Description

A callback for when a control handle was dragged in the Scene.

Use this method to apply any necessary constraints to the bounding volume.
