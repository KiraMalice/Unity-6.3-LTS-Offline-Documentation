---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.PrimitiveBoundsHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.PrimitiveBoundsHandle.html"
source_sha256: f1c633d46e6ce2d66dfc38ee742db7eedf92bc1096e1bc9589ea5b5f66c1fb58
---

# PrimitiveBoundsHandle

class in
UnityEditor.IMGUI.Controls

## Declaration

```csharp

```

### Description

Base class for a compound handle to edit a bounding volume in the Scene view.

This class allows you to display a shape with up to six control handles for simultaneously editing the size and center of a bounding volume. Dragging on any one control handle will expand the volume along the control handle's axis. All classes that inherit from this class also gain the following modifier keys while a control handle is being dragged:  
  
• **Alt**: Pin the [center](IMGUI.Controls.PrimitiveBoundsHandle-center.md) of the volume to its location at the time the control handle was clicked and grow the size in both directions along the control handle's axis of movement.  
• **Shift**: Uniformly scale the volume along all enabled [axes](IMGUI.Controls.PrimitiveBoundsHandle-axes.md) in proportion to its size at the time the control handle was clicked.  
  
The handle rendered by this class's [DrawHandle](IMGUI.Controls.PrimitiveBoundsHandle.DrawHandle.md) method is affected by global state in the [Handles](Handles.md) class, such as [Handles.matrix](Handles-matrix.md) and [Handles.color](Handles-color.md).  
  
Additional resources: [Editor.OnSceneGUI](Editor.OnSceneGUI.md), [Handles.SetCamera](Handles.SetCamera.md).

### Properties

| Property | Description |
| --- | --- |
| [axes](IMGUI.Controls.PrimitiveBoundsHandle-axes.md) | Flags specifying which axes should display control handles. |
| [center](IMGUI.Controls.PrimitiveBoundsHandle-center.md) | Returns or specifies the center of the bounding volume for the handle. |
| [handleColor](IMGUI.Controls.PrimitiveBoundsHandle-handleColor.md) | Returns or specifies the color of the control handles. |
| [midpointHandleDrawFunction](IMGUI.Controls.PrimitiveBoundsHandle-midpointHandleDrawFunction.md) | An optional CapFunction to use when displaying the control handles. Defaults to Handles.DotHandleCap if no value is specified. |
| [midpointHandleSizeFunction](IMGUI.Controls.PrimitiveBoundsHandle-midpointHandleSizeFunction.md) | The SizeFunction to specify how large the midpoint control handles should be. |
| [wireframeColor](IMGUI.Controls.PrimitiveBoundsHandle-wireframeColor.md) | Returns or specifies the color of the wireframe shape. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PrimitiveBoundsHandle](IMGUI.Controls.PrimitiveBoundsHandle-ctor.md) | Create a new instance of the PrimitiveBoundsHandle class. |

### Public Methods

| Method | Description |
| --- | --- |
| [DrawHandle](IMGUI.Controls.PrimitiveBoundsHandle.DrawHandle.md) | A function to display this instance in the current handle camera using its current configuration. |
| [SetColor](IMGUI.Controls.PrimitiveBoundsHandle.SetColor.md) | Sets handleColor and wireframeColor to the same value. |

### Protected Methods

| Method | Description |
| --- | --- |
| [DrawWireframe](IMGUI.Controls.PrimitiveBoundsHandle.DrawWireframe.md) | Draw a wireframe shape for this instance. Subclasses must implement this method. |
| [GetSize](IMGUI.Controls.PrimitiveBoundsHandle.GetSize.md) | Gets the current size of the bounding volume for this instance. |
| [IsAxisEnabled](IMGUI.Controls.PrimitiveBoundsHandle.IsAxisEnabled.md) | Gets a value indicating whether the specified axis is enabled for the current instance. |
| [OnHandleChanged](IMGUI.Controls.PrimitiveBoundsHandle.OnHandleChanged.md) | A callback for when a control handle was dragged in the Scene. |
| [SetSize](IMGUI.Controls.PrimitiveBoundsHandle.SetSize.md) | Sets the current size of the bounding volume for this instance. |

### Static Methods

| Method | Description |
| --- | --- |
| [DefaultMidpointHandleSizeFunction](IMGUI.Controls.PrimitiveBoundsHandle.DefaultMidpointHandleSizeFunction.md) | A SizeFunction that returns a fixed screen-space size. |
