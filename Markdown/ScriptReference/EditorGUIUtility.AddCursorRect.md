---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.AddCursorRect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.AddCursorRect.html"
source_sha256: f2275f951a6ece075755338c94dc1605320da31a1e2a2b4302be1175a31809ec
---

# [EditorGUIUtility](EditorGUIUtility.md).AddCursorRect

## Declaration

```csharp
public static void AddCursorRect(Rect position,
MouseCursor mouse);
```

## Declaration

```csharp
public static void AddCursorRect(Rect position,
MouseCursor mouse,
int controlID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The rectangle the control should be shown within. |
| mouse | The mouse cursor to use. |
| controlID | ID of a target control. |

### Description

Add a custom mouse pointer to a control.

```csharp
// Create a small window that has a color box in it.
// Hovering over it causes a Zoom mouse cursor to appear.  (The window is not
// zoomed however.)
using UnityEngine;
using UnityEditor;

public class AddCursorRectExample : EditorWindow
{
    [MenuItem("Examples/AddCursorRect Example")]
    static void addCursorRectExample()
    {
        AddCursorRectExample window =
            EditorWindow.GetWindowWithRect<AddCursorRectExample>(new Rect(0, 0, 180, 80));
        window.Show();
    }

    void OnGUI()
    {
        EditorGUI.DrawRect(new Rect(10, 10, 160, 60), new Color(0.5f, 0.5f, 0.85f));
        EditorGUI.DrawRect(new Rect(20, 20, 140, 40), new Color(0.9f, 0.9f, 0.9f));
        EditorGUIUtility.AddCursorRect(new Rect(20, 20, 140, 40), MouseCursor.Zoom);
    }
}
```
