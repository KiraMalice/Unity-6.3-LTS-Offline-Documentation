---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.CreateGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.CreateGUI.html"
source_sha256: cd9998f0dc3a1dce7973e11a492878908c93e282d586f2f84027775326f5091b
---

# [EditorWindow](EditorWindow.md).CreateGUI()

## Declaration

```csharp

```

### Description

`CreateGUI` is called when the EditorWindow's rootVisualElement is ready to be populated.

Use `CreateGUI` to add UI Toolkit UI elements to your window.   
  
When creating a custom Editor window, follow these guidelines:

- Put code dependent on UXML/USS loading in the [CreateGUI](EditorWindow.CreateGUI.md) method to ensure that all necessary assets are available.
- Keep the event registration code inside [CreateGUI](EditorWindow.CreateGUI.md) or after [CreateGUI](EditorWindow.CreateGUI.md) is called.

It's important to note that `CreateGUI` might not be called before the first call to [Update](EditorWindow.Update.md).
For more information, refer to [the order of execution of the Editor window](EditorWindow.md).  
  
For an example on how to create an Editor window to react to user input, refer to [Create a custom Editor window with C# script](../Manual/UIE-HowTo-CreateEditorWindow.md).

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
