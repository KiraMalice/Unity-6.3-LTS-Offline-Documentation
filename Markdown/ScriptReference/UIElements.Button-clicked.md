---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Button-clicked.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Button-clicked.html"
source_sha256: 37c889b89b5edc8226f588b9ebcb0a8a3f8990bd5956f7f0186dc12f662b9c34
---

# [Button](UIElements.Button.md).clicked

## Declaration

```csharp

```

### Description

Callback triggered when the button is clicked.

This is a shortcut for modifying [Clickable.clicked](UIElements.Clickable-clicked.md). It is provided as a convenience. When you add or remove actions from clicked, it adds or removes them from `Clickable.clicked` automatically.
  
  
The following example shows how to use the clicked event to print a message to the console when the button is clicked.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEngine.UIElements;

public class ButtonExample : EditorWindow
{
    [MenuItem("Window/Button Example")]
    public static void ShowExample()
    {
        GetWindow<ButtonExample>();
    }

    void CreateGUI()
    {
        var button = new Button { text = "Click me" };
        button.clicked += OnClick;

        rootVisualElement.Add(button);
    }

    void OnClick()
    {
        Debug.Log("Clicked!");
    }
}
```
