---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.EndWindows.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.EndWindows.html"
source_sha256: c5224177479c4d69c00d43e5e82f7572f622205e4c39e3441a5fb119f233a72b
---

# [EditorWindow](EditorWindow.md).EndWindows

## Declaration

```csharp
public void EndWindows();
```

### Description

Close a window group started with [EditorWindow.BeginWindows](EditorWindow.BeginWindows.md).

![](../../StaticFiles/ScriptRefImages/GUIWindowDemo.png)
  
*Simple editor Window with a window and a button inside.*

```csharp
using UnityEditor;
using UnityEngine;
using System.Collections;

public class IMGUIWindowDemo : EditorWindow
{
    // The position of the window
    public Rect windowRect = new Rect(100, 100, 200, 200);
    void OnGUI()
    {
        BeginWindows();

        // All GUI.Window or GUILayout.Window must come inside here
        windowRect = GUILayout.Window(1, windowRect, DoWindow, "Hi There");

        EndWindows();
    }

    // The window function. This works just like ingame GUI.Window
    void DoWindow(int unusedWindowID)
    {
        GUILayout.Button("Hi");
        GUI.DragWindow();
    }

    // Add menu item to show this demo.
    [MenuItem("Test/GUIWindow Demo")]
    static void Init()
    {
        EditorWindow.GetWindow(typeof(IMGUIWindowDemo));
    }
}
```

The placement of the [BeginWindows](EditorWindow.BeginWindows.md) / [EndWindows](EditorWindow.EndWindows.md) pair determines where popup windows will appear; all windows are clipped to the clipping area
defined by [GUI.BeginGroup](GUI.BeginGroup.md) or [GUI.BeginScrollView](GUI.BeginScrollView.md). A small example of that:  
  
![](../../StaticFiles/ScriptRefImages/GUIWindowDemo2.png)  
*Simple editor window with a window and a button inside using scroll bars.*

```csharp
using UnityEditor;
using UnityEngine;
using System.Collections;

public class IMGUIWindowDemo2 : EditorWindow
{
    // The position of the window
    public Rect windowRect = new Rect(100, 100, 200, 200);

    // Scroll position
    public Vector2 scrollPos = Vector2.zero;

    void OnGUI()
    {
        // Set up a scroll view
        scrollPos = GUI.BeginScrollView(new Rect(0, 0, position.width, position.height), scrollPos, new Rect(0, 0, 1000, 1000));

        // Same code as before - make a window. Only now, it's INSIDE the scrollview
        BeginWindows();
        windowRect = GUILayout.Window(1, windowRect, DoWindow, "Hi There");
        EndWindows();
        // Close the scroll view
        GUI.EndScrollView();
    }

    void DoWindow(int unusedWindowID)
    {
        GUILayout.Button("Hi");
        GUI.DragWindow();
    }

    [MenuItem("Test/GUIWindow Demo 2")]
    static void Init()
    {
        EditorWindow.GetWindow(typeof(IMGUIWindowDemo2));
    }
}
```
