---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.Awake.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.Awake.html"
source_sha256: 9035b595069c9bdfda00ee0355217e1c8609629256343e6539f1ce6059197040
---

# [EditorWindow](EditorWindow.md).Awake

## Declaration

```csharp

```

### Description

Called as the new window is opened.

[Awake](EditorWindow.Awake.md)() message is called as a new editor window starts. This is
similar to how an [Awake](EditorWindow.Awake.md)() is called as an GameObject starts.

```csharp
// Show how Awake is called as an Editor Window starts
// In the script, the Awake message changes the string variable.

using UnityEditor;
using UnityEngine;
using UnityEngine.UIElements;

public class AwakeExample : EditorWindow
{
    static string s_Text = "hello";

    [MenuItem("Examples/Awake Example")]

    public static void ShowExample()
    {
        AwakeExample wnd = GetWindow<AwakeExample>();
        wnd.titleContent = new GUIContent("AwakeExample");
    }

    public void CreateGUI()
    {
        var label = new Label("Text: " + s_Text);
        rootVisualElement.Add(label);
    }

    public void Awake()
    {
        Debug.Log("Awake");
        s_Text = "demo";
    }

    public void OnDestroy()
    {
        Debug.Log("OnDestroy");
    }
}
```
