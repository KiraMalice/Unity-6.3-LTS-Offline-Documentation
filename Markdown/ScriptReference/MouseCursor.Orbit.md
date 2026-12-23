---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MouseCursor.Orbit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MouseCursor.Orbit.html"
source_sha256: 61e1ad3c813e32fe7cf8bc6135cf75631a2cf3a26e80696e48382fe363001fcb
---

# [MouseCursor](MouseCursor.md).Orbit

## Declaration

```csharp

```

### Description

Cursor with an eye for orbit.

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
