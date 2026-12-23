---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.CapsuleBoundsHandle.OnHandleChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.CapsuleBoundsHandle.OnHandleChanged.html"
source_sha256: 39750ca00981687c098fc404d852465bcb728488756e393902a68125b147aaee
---

# [CapsuleBoundsHandle](IMGUI.Controls.CapsuleBoundsHandle.md).OnHandleChanged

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

This method ensures that the radius axes scale uniformly and that the [height](IMGUI.Controls.CapsuleBoundsHandle-height.md) and [radius](IMGUI.Controls.CapsuleBoundsHandle-radius.md) parameters cannot fall outside their acceptable ranges relative to one another.  
  
The height control handles cannot be made smaller than the diameter. Enlarging the diameter handles automatically increases the height if needed. The height value at the time the control was clicked is preferred until the user releases the control handle.
