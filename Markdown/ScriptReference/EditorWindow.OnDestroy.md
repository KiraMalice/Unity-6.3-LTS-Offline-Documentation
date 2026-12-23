---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.OnDestroy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.OnDestroy.html"
source_sha256: 3f06c6f0cebf0fef0323244bdc151a4fb2a6a93a9b77ebbda281cb095027917d
---

# [EditorWindow](EditorWindow.md).OnDestroy()

## Declaration

```csharp

```

### Description

OnDestroy is called to close the EditorWindow window.

![](../../StaticFiles/ScriptRefImages/EditorWindowOnDestroy.png)
  
*A simple example of OnDestroy()*

```csharp
// Close the window when the Button is pressed. The window
// will receive an OnDestroy() call.

using UnityEditor;
using UnityEngine;
using UnityEngine.UIElements;

public class OnDestroyExample : EditorWindow
{
    [MenuItem("Examples/OnDestroy Example")]
    public static void ShowExample()
    {
        OnDestroyExample wnd = GetWindow<OnDestroyExample>();
        wnd.titleContent = new GUIContent("OnDestroy Example");
    }

    public void CreateGUI()
    {
        Button closebutton = new Button();
        closebutton.text = "Close!";
        closebutton.clicked += () =>
        {
            this.Close();
        };

        rootVisualElement.Add(closebutton);
    }
    void OnDestroy()
    {
        Debug.Log("Destroyed...");
    }
}
```
