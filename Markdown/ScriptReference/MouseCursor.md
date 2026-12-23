---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MouseCursor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MouseCursor.html"
source_sha256: 04b5983c1bc6814161b2ba9fef492d9b7847925cc8898e1da2c2286dab5fc746
---

# MouseCursor

enumeration

## Declaration

```csharp

```

### Description

Custom mouse cursor shapes used with EditorGUIUtility.AddCursorRect.

```csharp
//Create a folder and name it “Editor” if this doesn’t already exist
//Put this script in the folder

//This script creates a new menu (“Examples”) and a menu item (“Mouse Cursor”). Click on this option. This displays a small window that has a color box in it.
//Hover over the colored box to cause an Orbit mouse cursor to appear.


using UnityEngine;
using UnityEditor;

public class MouseCursorExample : EditorWindow
{
    [MenuItem("Examples/MouseCursorRect Example")]
    static void AddCursorRectExample()
    {
        MouseCursorExample window =
            EditorWindow.GetWindowWithRect<MouseCursorExample>(new Rect(0, 0, 180, 80));
        window.Show();
    }

    void OnGUI()
    {
        EditorGUI.DrawRect(new Rect(10, 10, 160, 60), new Color(0.5f, 0.5f, 0.85f));
        EditorGUI.DrawRect(new Rect(20, 20, 140, 40), new Color(0.9f, 0.9f, 0.9f));
        EditorGUIUtility.AddCursorRect(new Rect(20, 20, 140, 40), MouseCursor.Orbit);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [Arrow](MouseCursor.Arrow.md) | Normal pointer arrow. |
| [Text](MouseCursor.Text.md) | Text cursor. |
| [ResizeVertical](MouseCursor.ResizeVertical.md) | Vertical resize arrows. |
| [ResizeHorizontal](MouseCursor.ResizeHorizontal.md) | Horizontal resize arrows. |
| [Link](MouseCursor.Link.md) | Arrow with a Link badge (for assigning pointers). |
| [SlideArrow](MouseCursor.SlideArrow.md) | Arrow with small arrows for indicating sliding at number fields. |
| [ResizeUpRight](MouseCursor.ResizeUpRight.md) | Resize up-right for window edges. |
| [ResizeUpLeft](MouseCursor.ResizeUpLeft.md) | Resize up-Left for window edges. |
| [MoveArrow](MouseCursor.MoveArrow.md) | Arrow with the move symbol next to it for the sceneview. |
| [RotateArrow](MouseCursor.RotateArrow.md) | Arrow with the rotate symbol next to it for the sceneview. |
| [ScaleArrow](MouseCursor.ScaleArrow.md) | Arrow with the scale symbol next to it for the sceneview. |
| [ArrowPlus](MouseCursor.ArrowPlus.md) | Arrow with the plus symbol next to it. |
| [ArrowMinus](MouseCursor.ArrowMinus.md) | Arrow with the minus symbol next to it. |
| [Pan](MouseCursor.Pan.md) | Cursor with a dragging hand for pan. |
| [Orbit](MouseCursor.Orbit.md) | Cursor with an eye for orbit. |
| [Zoom](MouseCursor.Zoom.md) | Cursor with a magnifying glass for zoom. |
| [FPS](MouseCursor.FPS.md) | Cursor with an eye and stylized arrow keys for FPS navigation. |
| [CustomCursor](MouseCursor.CustomCursor.md) | The current user defined cursor. |
| [SplitResizeUpDown](MouseCursor.SplitResizeUpDown.md) | Up-Down resize arrows for window splitters. |
| [SplitResizeLeftRight](MouseCursor.SplitResizeLeftRight.md) | Left-Right resize arrows for window splitters. |
