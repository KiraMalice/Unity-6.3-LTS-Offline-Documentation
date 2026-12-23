---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.SphereBoundsHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.SphereBoundsHandle.html"
source_sha256: 70b5cf58536ac451c3b4dc1313ab91550879bbd22a6c328d25110da2c6dec3d4
---

# SphereBoundsHandle

class in
UnityEditor.IMGUI.Controls

/

Inherits from:[IMGUI.Controls.PrimitiveBoundsHandle](IMGUI.Controls.PrimitiveBoundsHandle.md)

## Declaration

```csharp

```

### Description

A compound handle to edit a sphere-shaped bounding volume in the Scene view.

A sphere volume is defined by only a [radius](IMGUI.Controls.SphereBoundsHandle-radius.md) parameter, and so dragging a handle will always scale the volume uniformly.  
  
![](../../StaticFiles/ScriptRefImages/SphereBoundsHandle.png)
*2D and 3D SphereBoundsHandle in the Scene View.*  
  
Additional resources: [PrimitiveBoundsHandle](IMGUI.Controls.PrimitiveBoundsHandle.md).

### Properties

| Property | Description |
| --- | --- |
| [radius](IMGUI.Controls.SphereBoundsHandle-radius.md) | Returns or specifies the radius of the sphere bounding volume. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SphereBoundsHandle](IMGUI.Controls.SphereBoundsHandle-ctor.md) | Create a new instance of the SphereBoundsHandle class. |

### Protected Methods

| Method | Description |
| --- | --- |
| [DrawWireframe](IMGUI.Controls.SphereBoundsHandle.DrawWireframe.md) | Draw a wireframe sphere for this instance. |
| [OnHandleChanged](IMGUI.Controls.SphereBoundsHandle.OnHandleChanged.md) | A callback for when a control handle was dragged in the Scene. |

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
| [SetSize](IMGUI.Controls.PrimitiveBoundsHandle.SetSize.md) | Sets the current size of the bounding volume for this instance. |

### Static Methods

| Method | Description |
| --- | --- |
| [DefaultMidpointHandleSizeFunction](IMGUI.Controls.PrimitiveBoundsHandle.DefaultMidpointHandleSizeFunction.md) | A SizeFunction that returns a fixed screen-space size. |
