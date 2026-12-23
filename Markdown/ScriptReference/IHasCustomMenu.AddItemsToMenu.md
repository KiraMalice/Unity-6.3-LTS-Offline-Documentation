---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IHasCustomMenu.AddItemsToMenu.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IHasCustomMenu.AddItemsToMenu.html"
source_sha256: a76837c658570bae0df18b40abecc3697a517c6b500011af41717a178cbc2228
---

# [IHasCustomMenu](IHasCustomMenu.md).AddItemsToMenu

## Declaration

```csharp
public void AddItemsToMenu(GenericMenu menu);
```

### Description

Adds your custom menu items to an Editor Window.

The following example shows how you can implement this method in a class that derives from [EditorWindow](EditorWindow.md) and implements IHasCustomMenu.

```csharp
using UnityEngine;
using UnityEditor;

public class CustomMenuExample : EditorWindow, IHasCustomMenu
{
    [MenuItem("MyWindows/Custom Menu Window Example")]
    static void ShowCustomWindow()
    {
        GetWindow<CustomMenuExample>().Show();
    }

    public void AddItemsToMenu(GenericMenu menu)
    {
        menu.AddItem(new GUIContent("Hello"), false, OnHello);
    }

    void OnHello()
    {
        Debug.Log("Hello!");
    }
}
```
