---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DropdownMenu.AppendSeparator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DropdownMenu.AppendSeparator.html"
source_sha256: 3eba793551a8ce92c59d30aa1b5aef4006a08d76bd03860c236fc89b0da255d2
---

# [DropdownMenu](UIElements.DropdownMenu.md).AppendSeparator

## Declaration

```csharp
public void AppendSeparator(string subMenuPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| subMenuPath | The submenu path to add the separator to. Path components are delimited by forward slashes ('/'). |

### Description

Adds a separator line in the menu.

The separator is added at the end of the current item list.

```csharp
using UnityEditor;
using UnityEngine;
using UnityEngine.UIElements;

public class ContextMenuWindow : EditorWindow
{
    [MenuItem("My/Context Menu Window")]
    static void ShowMe() => GetWindow<ContextMenuWindow>();

    void CreateGUI()
    {
        var contextMenuContainer = new VisualElement();
        contextMenuContainer.style.flexGrow = 1;
        contextMenuContainer.AddManipulator(new ContextualMenuManipulator(e =>
        {
            e.menu.AppendAction("My Action 1", a => Debug.Log("My Action 1 Works"), DropdownMenuAction.Status.Normal);
            e.menu.AppendSeparator();
            e.menu.AppendAction("My Action 2", a => Debug.Log("My Action 2 Works"), DropdownMenuAction.Status.Normal);

            e.menu.AppendAction("Submenu/My Action 3", a => Debug.Log("My Action 3 Works"), DropdownMenuAction.Status.Normal);
            e.menu.AppendSeparator("Submenu/");
            e.menu.AppendAction("Submenu/My Action 4", a => Debug.Log("My Action 4 Works"), DropdownMenuAction.Status.Normal);
        }));

        rootVisualElement.Add(contextMenuContainer);
    }
}
```
