---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.html"
source_sha256: 6a29a31f879fe6ec138851a9d7a98c6637c41cb82402f0ee83630e8018996a19
---

# Handles

class in
UnityEditor

## Declaration

```csharp

```

### Description

Custom 3D GUI controls and drawing in the Scene view.

Handles are the 3D controls that Unity uses to manipulate items in the Scene view. There are a number of built-in Handle GUIs, such as the familiar tools to position, scale and rotate an object via the Transform component. However, it is also possible to define your own Handle GUIs to use with custom component editors. Such GUIs can be a very useful way to edit procedurally-generated Scene content, "invisible" items and groups of related objects, such as waypoints and location markers.  
  
You can also supplement the 3D Handle GUI in the Scene with 2D buttons and other controls overlaid on the Scene view. This is done by enclosing standard Unity GUI calls in a [Handles.BeginGUI](Handles.BeginGUI.md) and [Handles.EndGUI](Handles.EndGUI.md) pair within the [Editor.OnSceneGUI](Editor.OnSceneGUI.md) function. You can use [HandleUtility.GUIPointToWorldRay](HandleUtility.GUIPointToWorldRay.md) and [HandleUtility.WorldToGUIPoint](HandleUtility.WorldToGUIPoint.md) to convert coordinates between 2D GUI and 3D world coordinates.

```csharp
using UnityEngine;
using UnityEditor;
public class ExampleScript : MonoBehaviour
{
    public float value = 7.0f;
}

// A tiny custom editor for ExampleScript component
[CustomEditor(typeof(ExampleScript))]
public class ExampleEditor : Editor
{
    // Custom in-scene UI for when ExampleScript
    // component is selected.
    public void OnSceneGUI()
    {
        var t = target as ExampleScript;
        var tr = t.transform;
        var pos = tr.position;
        // display an orange disc where the object is
        var color = new Color(1, 0.8f, 0.4f, 1);
        Handles.color = color;
        Handles.DrawWireDisc(pos, tr.up, 1.0f);
        // display object "value" in scene
        GUI.color = color;
        Handles.Label(pos, t.value.ToString("F1"));
    }
}
```

![](../../StaticFiles/ScriptRefImages/HandlesExample.png).

### Static Properties

| Property | Description |
| --- | --- |
| [centerColor](Handles-centerColor.md) | Color to use for handles that represent the center of something. |
| [color](Handles-color.md) | Sets the color of handles. Color is a persistent state and affects any handles drawn after it is set. Use DrawingScope to set the color for a block of handles without affecting the color of other handles. |
| [currentCamera](Handles-currentCamera.md) | Gets or sets the camera that is currently rendering. |
| [elementColor](Handles-elementColor.md) | The default color of objects in an Edit Mode. |
| [elementPreselectionColor](Handles-elementPreselectionColor.md) | Color to use to highlight an unselected object currently under the mouse pointer in a custom Edit Mode. |
| [elementSelectionColor](Handles-elementSelectionColor.md) | The color of selected objects in a Edit Mode. |
| [inverseMatrix](Handles-inverseMatrix.md) | The inverse of the matrix for all handle operations. |
| [lighting](Handles-lighting.md) | Are handles lit? |
| [lineThickness](Handles-lineThickness.md) | Retrieves the user preference setting that controls the thickness of tool handle lines. (Read Only) |
| [matrix](Handles-matrix.md) | Matrix for all handle operations. This is used by functions in HandleUtility and Handles to transform controls. |
| [preselectionColor](Handles-preselectionColor.md) | Color to use to highlight an unselected handle currently under the mouse pointer. |
| [secondaryColor](Handles-secondaryColor.md) | Soft color to use for for general things. |
| [selectedColor](Handles-selectedColor.md) | Color to use for the currently active handle. |
| [UIColliderHandleColor](Handles.UIColliderHandleColor.md) | Color to use for the uGUI's padding visualization. |
| [xAxisColor](Handles-xAxisColor.md) | Color to use for handles that manipulates the X coordinate of something. |
| [yAxisColor](Handles-yAxisColor.md) | Color to use for handles that manipulates the Y coordinate of something. |
| [zAxisColor](Handles-zAxisColor.md) | Color to use for handles that manipulates the Z coordinate of something. |
| [zTest](Handles-zTest.md) | zTest of the handles. |

### Static Methods

| Method | Description |
| --- | --- |
| [ArrowHandleCap](Handles.ArrowHandleCap.md) | Draw an arrow like those used by the move tool. |
| [BeginGUI](Handles.BeginGUI.md) | Begin a 2D GUI block inside the 3D handle GUI. |
| [Button](Handles.Button.md) | Make a 3D Button. |
| [CircleHandleCap](Handles.CircleHandleCap.md) | Draw a circle handle. Pass this into handle functions. |
| [ClearCamera](Handles.ClearCamera.md) | Clears the camera. |
| [ConeHandleCap](Handles.ConeHandleCap.md) | Draw a cone handle. Pass this into handle functions. |
| [CubeHandleCap](Handles.CubeHandleCap.md) | Draw a cube handle. Pass this into handle functions. |
| [CylinderHandleCap](Handles.CylinderHandleCap.md) | Draw a cylinder handle. Pass this into handle functions. |
| [Disc](Handles.Disc.md) | Make a 3D disc that can be dragged with the mouse. |
| [DotHandleCap](Handles.DotHandleCap.md) | Draw a dot handle. Pass this into handle functions. |
| [DrawAAConvexPolygon](Handles.DrawAAConvexPolygon.md) | Draw anti-aliased convex polygon specified with point array. |
| [DrawAAPolyLine](Handles.DrawAAPolyLine.md) | Draw anti-aliased line specified with point array and width. |
| [DrawBezier](Handles.DrawBezier.md) | Draw textured bezier line through start and end points with the given tangents. |
| [DrawCamera](Handles.DrawCamera.md) | Draws a camera inside a rectangle. |
| [DrawDottedLine](Handles.DrawDottedLine.md) | Draw a dotted line from p1 to p2. |
| [DrawDottedLines](Handles.DrawDottedLines.md) | Draw a list of dotted line segments. |
| [DrawGizmos](Handles.DrawGizmos.md) | Draw the Gizmos for the specified camera. |
| [DrawLine](Handles.DrawLine.md) | Draws a line from p1 to p2. |
| [DrawLines](Handles.DrawLines.md) | Draw a list of line segments. |
| [DrawOutline](Handles.DrawOutline.md) | Draws an outline around the specified GameObjects in the Scene View. |
| [DrawPolyLine](Handles.DrawPolyLine.md) | Draw a line going through the list of points. |
| [DrawSelectionFrame](Handles.DrawSelectionFrame.md) | Creates a square at a position and rotation with a specified size. |
| [DrawSolidArc](Handles.DrawSolidArc.md) | Draw a circular sector (pie piece) in 3D space. |
| [DrawSolidDisc](Handles.DrawSolidDisc.md) | Draw a solid flat disc in 3D space. |
| [DrawSolidRectangleWithOutline](Handles.DrawSolidRectangleWithOutline.md) | Draw a solid outlined rectangle in 3D space. |
| [DrawTexture3DSDF](Handles.DrawTexture3DSDF.md) | Draws a 3D texture using Signed Distance Field rendering mode in 3D space. |
| [DrawTexture3DSlice](Handles.DrawTexture3DSlice.md) | Draws a 3D texture using Slice rendering mode in 3D space. |
| [DrawTexture3DVolume](Handles.DrawTexture3DVolume.md) | Draws a 3D texture using Volume rendering mode in 3D space. |
| [DrawWireArc](Handles.DrawWireArc.md) | Draws a circular arc in 3D space. |
| [DrawWireCube](Handles.DrawWireCube.md) | Draw a wireframe box with center and size. |
| [DrawWireDisc](Handles.DrawWireDisc.md) | Draws the outline of a flat disc in 3D space. |
| [EndGUI](Handles.EndGUI.md) | End a 2D GUI block and get back to the 3D handle GUI. |
| [FreeMoveHandle](Handles.FreeMoveHandle.md) | Make an unconstrained movement handle. |
| [FreeRotateHandle](Handles.FreeRotateHandle.md) | Make an unconstrained rotation handle. |
| [GetMainGameViewSize](Handles.GetMainGameViewSize.md) | Get the width and height of the main game view. |
| [Label](Handles.Label.md) | Creates a text label for a handle that is positioned in 3D space. |
| [MakeBezierPoints](Handles.MakeBezierPoints.md) | Retuns an array of points to representing the bezier curve. |
| [PositionHandle](Handles.PositionHandle.md) | Make a position handle. |
| [RadiusHandle](Handles.RadiusHandle.md) | Make a Scene view radius handle. |
| [RectangleHandleCap](Handles.RectangleHandleCap.md) | Draw a rectangle handle. Pass this into handle functions. |
| [RotationHandle](Handles.RotationHandle.md) | Make a Scene view rotation handle. |
| [ScaleHandle](Handles.ScaleHandle.md) | Make a Scene view scale handle. |
| [ScaleSlider](Handles.ScaleSlider.md) | Make a directional scale slider. |
| [ScaleValueHandle](Handles.ScaleValueHandle.md) | Make a 3D handle that scales a single float. |
| [SetCamera](Handles.SetCamera.md) | Set the current camera so all Handles and Gizmos are draw with its settings. |
| [ShouldRenderGizmos](Handles.ShouldRenderGizmos.md) | Determines whether or not to draw Gizmos. |
| [Slider](Handles.Slider.md) | Make a 3D slider that moves along one axis. |
| [Slider2D](Handles.Slider2D.md) | Make a 3D slider that moves along a plane defined by two axes. |
| [SnapToGrid](Handles.SnapToGrid.md) | Rounds each Transform.position or Vector3 to the closest multiple of EditorSnapSettings.gridSize. |
| [SnapValue](Handles.SnapValue.md) | Rounds value to the closest multiple of snap if snapping is active. Note that snap can only be positive. |
| [SphereHandleCap](Handles.SphereHandleCap.md) | Draw a sphere handle. Pass this into handle functions. |
| [TransformHandle](Handles.TransformHandle.md) | Creates a transform handle. |

### Delegates

| Delegate | Description |
| --- | --- |
| [CapFunction](Handles.CapFunction.md) | The function to use for drawing the handle e.g. Handles.RectangleCap. |
| [SizeFunction](Handles.SizeFunction.md) | A delegate type for getting a handle's size based on its current position. |
