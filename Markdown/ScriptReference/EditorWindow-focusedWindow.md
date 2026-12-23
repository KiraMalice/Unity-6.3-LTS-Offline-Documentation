---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow-focusedWindow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow-focusedWindow.html"
source_sha256: 971de2daad59629923c977f7a47ff2d609add80e223e32ed068bda626b8543bb
---

# [EditorWindow](EditorWindow.md).focusedWindow

## Declaration

```csharp
public static EditorWindow focusedWindow;
```

### Description

The EditorWindow which currently has keyboard focus. (Read Only)

`focusedWindow` can be null if no window has focus.  
  
Additional resources: [mouseOverWindow](EditorWindow-mouseOverWindow.md), [Focus](EditorWindow.Focus.md).  
  
![](../../StaticFiles/ScriptRefImages/focusedWindowEx.png)  
*Focus other windows with a mouse click.*

```csharp
using UnityEngine;
using UnityEditor;
using UnityEngine.UIElements;

// Print the name of the focused window to a label.
public class FocusedWindow : EditorWindow
{
    [MenuItem("Examples/Focused Window")]
    public static void ShowExample()
    {
        FocusedWindow wnd = GetWindow<FocusedWindow>();
        wnd.titleContent = new GUIContent("Focused Window Example");
    }

    public void CreateGUI()
    {
        var label = new Label();
        rootVisualElement.Add(label);

        EditorApplication.update += UpdateLabel;

        void UpdateLabel()
        {
            label.text = EditorWindow.focusedWindow != null
                ? EditorWindow.focusedWindow.ToString()
                : "No focused window";
        }
    }
}
```
