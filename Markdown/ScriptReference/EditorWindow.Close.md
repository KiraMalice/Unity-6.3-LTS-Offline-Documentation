---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.Close.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.Close.html"
source_sha256: ca2759c21a7a4ed3455116589df22c6e59f93e659bf9f946d9ac756b6c1cadc5
---

# [EditorWindow](EditorWindow.md).Close

## Declaration

```csharp
public void Close();
```

### Description

Close the editor window.

This will destroy the editor window.  
  
![](../../StaticFiles/ScriptRefImages/EditorWindowClose.png)  
*Simple example to show Close()*

```csharp
using UnityEditor;
using UnityEngine;
using UnityEngine.UIElements;

public class CloseWindow : EditorWindow
{
    [MenuItem("Examples/Close Window")]
    public static void ShowExample()
    {
        CloseWindow wnd = GetWindow<CloseWindow>();
        wnd.titleContent = new GUIContent("CloseWindow");
    }

    public void CreateGUI()
    {
        var closeButton = new Button();
        closeButton.text = "Close!";
        closeButton.clicked += () =>
        {
            this.Close();
        };

        rootVisualElement.Add(closeButton);
    }
}
```
