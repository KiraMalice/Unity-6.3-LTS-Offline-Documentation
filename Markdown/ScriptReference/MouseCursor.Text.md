---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MouseCursor.Text.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MouseCursor.Text.html"
source_sha256: 1d75079ad808c3e6b2d761d6c36bfd91f7128c4def54c6b7814a549fc3d700e7
---

# [MouseCursor](MouseCursor.md).Text

## Declaration

```csharp

```

### Description

Text cursor.

```csharp
//Create a folder and name it “Editor” if this doesn’t already exist
//Put this script in the folder

//This script creates a new menu (“Examples”) and a menu item (“Mouse Cursor”). Click on this option. This displays a small window that has a color box in it.
//Hover over the colored box to cause a Text symbol mouse cursor to appear.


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
        EditorGUIUtility.AddCursorRect(new Rect(20, 20, 140, 40), MouseCursor.Text);
    }
}
```
