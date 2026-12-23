---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.Update.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.Update.html"
source_sha256: a5603838934dc68c1388d0214aeae1dd01b5e500b8f39b03d80864ed510d7fae
---

# [EditorWindow](EditorWindow.md).Update()

## Declaration

```csharp

```

### Description

Called multiple times per second on all visible windows.

This callback is triggered from [EditorApplication.update](EditorApplication-update.md).

```csharp
// The window appears in front of the Editor.
// The window shows the type of a Unity object the cursor is over.

using UnityEngine;
using UnityEditor;
using UnityEngine.UIElements;

public class MouseOverWindowExample : EditorWindow
{
    [MenuItem("Examples/Mouse Over Example")]
    static void Init()
    {
        GetWindow<MouseOverWindowExample>("mouseOver");
    }

    Label m_Label;

    void CreateGUI()
    {
        m_Label = new Label();
        rootVisualElement.Add(m_Label);
    }

    void Update()
    {
        EditorWindow window = EditorWindow.mouseOverWindow;
        if (window != null)
            Debug.Log(window.ToString());
        string windowName = window != null ? window.ToString() : "(none)";
        m_Label.text = $"Mouse over: {windowName}";
    }
}
```
