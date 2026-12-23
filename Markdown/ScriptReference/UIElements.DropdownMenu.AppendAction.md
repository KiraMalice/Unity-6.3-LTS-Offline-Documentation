---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DropdownMenu.AppendAction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DropdownMenu.AppendAction.html"
source_sha256: e16f88b41ef39a2c6cc91050c1cc49008be75d0e2bf3f0fc79f5ebfad8ee9c3d
---

# [DropdownMenu](UIElements.DropdownMenu.md).AppendAction

## Declaration

```csharp
public void AppendAction(string actionName,
Action<DropdownMenuAction> action,
Func<DropdownMenuAction,Status> actionStatusCallback,
object userData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| actionName | The name of the item. This name is displayed in the dropdown menu. |
| action | The callback to execute when the user selects this item in the menu. |
| actionStatusCallback | The callback to execute to determine the status of this item. |
| userData | The object to store in the `userData` property of the [DropdownMenuAction](UIElements.DropdownMenuAction.md) item. |

### Description

Adds an item that executes an action in the dropdown menu.

The item is added to the end of the current item list.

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
            e.menu.AppendAction("Submenu/My Action 1", a => Debug.Log("My Action 1 Works"), action =>
            {
                action.tooltip = "Status dependent tooltip";
                return DropdownMenuAction.Status.Normal;
            }, null);
        }));

        rootVisualElement.Add(contextMenuContainer);
    }
}
```

---

## Declaration

```csharp
public void AppendAction(string actionName,
Action<DropdownMenuAction> action,
UIElements.DropdownMenuAction.Status status);
```

### Parameters

| Parameter | Description |
| --- | --- |
| actionName | The name of the item. This name is displayed in the dropdown menu. |
| action | The callback to execute when the user selects this item in the menu. |
| status | The status of the item. |

### Description

Adds an item that executes an action in the dropdown menu.

The item is added to the end of the current item list.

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
        }));

        rootVisualElement.Add(contextMenuContainer);
    }
}
```
