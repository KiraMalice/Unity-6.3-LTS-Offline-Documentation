---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.SphereBoundsHandle.OnHandleChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.SphereBoundsHandle.OnHandleChanged.html"
source_sha256: f8e000949e50bf8ac57d183c10e54cb7583ed7826db4d06e62c10beae8456489
---

# [SphereBoundsHandle](IMGUI.Controls.SphereBoundsHandle.md).OnHandleChanged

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

This method ensures that all axes always scale uniformly.
