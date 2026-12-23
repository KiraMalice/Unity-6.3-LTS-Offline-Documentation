---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.BoxBoundsHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.BoxBoundsHandle.html"
source_sha256: 20884800cba335a0e675ff7dd54ae5bbe8069b0aea12d7b67c5b9b1b5a05f212
---

# BoxBoundsHandle

class in
UnityEditor.IMGUI.Controls

/

Inherits from:[IMGUI.Controls.PrimitiveBoundsHandle](IMGUI.Controls.PrimitiveBoundsHandle.md)

## Declaration

```csharp

```

### Description

A compound handle to edit a box-shaped bounding volume in the Scene view.

![](../../StaticFiles/ScriptRefImages/BoxBoundsHandle.png)
*2D and 3D BoxBoundsHandle in the Scene View.*  
  
Additional resources: [PrimitiveBoundsHandle](IMGUI.Controls.PrimitiveBoundsHandle.md).

### Properties

| Property | Description |
| --- | --- |
| [size](IMGUI.Controls.BoxBoundsHandle-size.md) | Returns or specifies the size of the bounding box. |

### Constructors

| Constructor | Description |
| --- | --- |
| [BoxBoundsHandle](IMGUI.Controls.BoxBoundsHandle-ctor.md) | Create a new instance of the BoxBoundsHandle class. |

### Protected Methods

| Method | Description |
| --- | --- |
| [DrawWireframe](IMGUI.Controls.BoxBoundsHandle.DrawWireframe.md) | Draw a wireframe box for this instance. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [axes](IMGUI.Controls.PrimitiveBoundsHandle-axes.md) | Flags specifying which axes should display control handles. |
| [center](IMGUI.Controls.PrimitiveBoundsHandle-center.md) | Returns or specifies the center of the bounding volume for the handle. |
| [handleColor](IMGUI.Controls.PrimitiveBoundsHandle-handleColor.md) | Returns or specifies the color of the control handles. |
| [midpointHandleDrawFunction](IMGUI.Controls.PrimitiveBoundsHandle-midpointHandleDrawFunction.md) | An optional CapFunction to use when displaying the control handles. Defaults to Handles.DotHandleCap if no value is specified. |
| [midpointHandleSizeFunction](IMGUI.Controls.PrimitiveBoundsHandle-midpointHandleSizeFunction.md) | The SizeFunction to specify how large the midpoint control handles should be. |
| [wireframeColor](IMGUI.Controls.PrimitiveBoundsHandle-wireframeColor.md) | Returns or specifies the color of the wireframe shape. |

### Public Methods

| Method | Description |
| --- | --- |
| [DrawHandle](IMGUI.Controls.PrimitiveBoundsHandle.DrawHandle.md) | A function to display this instance in the current handle camera using its current configuration. |
| [SetColor](IMGUI.Controls.PrimitiveBoundsHandle.SetColor.md) | Sets handleColor and wireframeColor to the same value. |

### Protected Methods

| Method | Description |
| --- | --- |
| [GetSize](IMGUI.Controls.PrimitiveBoundsHandle.GetSize.md) | Gets the current size of the bounding volume for this instance. |
| [IsAxisEnabled](IMGUI.Controls.PrimitiveBoundsHandle.IsAxisEnabled.md) | Gets a value indicating whether the specified axis is enabled for the current instance. |
| [OnHandleChanged](IMGUI.Controls.PrimitiveBoundsHandle.OnHandleChanged.md) | A callback for when a control handle was dragged in the Scene. |
| [SetSize](IMGUI.Controls.PrimitiveBoundsHandle.SetSize.md) | Sets the current size of the bounding volume for this instance. |

### Static Methods

| Method | Description |
| --- | --- |
| [DefaultMidpointHandleSizeFunction](IMGUI.Controls.PrimitiveBoundsHandle.DefaultMidpointHandleSizeFunction.md) | A SizeFunction that returns a fixed screen-space size. |
