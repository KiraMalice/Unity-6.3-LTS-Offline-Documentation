---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.CapsuleBoundsHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.CapsuleBoundsHandle.html"
source_sha256: 7b4ca11476539302af0b3af0fc909f997363b3633889f916ffa6a0aff36f8700
---

# CapsuleBoundsHandle

class in
UnityEditor.IMGUI.Controls

/

Inherits from:[IMGUI.Controls.PrimitiveBoundsHandle](IMGUI.Controls.PrimitiveBoundsHandle.md)

## Declaration

```csharp

```

### Description

A compound handle to edit a capsule-shaped bounding volume in the Scene view.

A capsule volume is defined by two parameters. The [height](IMGUI.Controls.CapsuleBoundsHandle-height.md) specifies the upper and lower bounds along the [heightAxis](IMGUI.Controls.CapsuleBoundsHandle-heightAxis.md), while the [radius](IMGUI.Controls.CapsuleBoundsHandle-radius.md) specifies the radius of the capsule's cross section between the upper and lower points on its height axis.  
  
![](../../StaticFiles/ScriptRefImages/CapsuleBoundsHandle.png)
*2D and 3D CapsuleBoundsHandle in the Scene View.*  
  
Additional resources: [PrimitiveBoundsHandle](IMGUI.Controls.PrimitiveBoundsHandle.md).

### Properties

| Property | Description |
| --- | --- |
| [height](IMGUI.Controls.CapsuleBoundsHandle-height.md) | Returns or specifies the height of the capsule bounding volume. |
| [heightAxis](IMGUI.Controls.CapsuleBoundsHandle-heightAxis.md) | Returns or specifies the axis in the handle's space to which height maps. The radius maps to the remaining axes. |
| [radius](IMGUI.Controls.CapsuleBoundsHandle-radius.md) | Returns or specifies the radius of the capsule bounding volume. |

### Constructors

| Constructor | Description |
| --- | --- |
| [CapsuleBoundsHandle](IMGUI.Controls.CapsuleBoundsHandle-ctor.md) | Create a new instance of the CapsuleBoundsHandle class. |

### Protected Methods

| Method | Description |
| --- | --- |
| [DrawWireframe](IMGUI.Controls.CapsuleBoundsHandle.DrawWireframe.md) | Draw a wireframe capsule for this instance. |
| [OnHandleChanged](IMGUI.Controls.CapsuleBoundsHandle.OnHandleChanged.md) | A callback for when a control handle was dragged in the Scene. |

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
