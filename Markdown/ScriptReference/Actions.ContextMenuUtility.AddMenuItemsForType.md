---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Actions.ContextMenuUtility.AddMenuItemsForType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Actions.ContextMenuUtility.AddMenuItemsForType.html"
source_sha256: 3287b8fa3c5f7a2ef9427255b8b86564cbe3d1d8838ac0f108111005462b3d30
---

# [ContextMenuUtility](Actions.ContextMenuUtility.md).AddMenuItemsForType

## Declaration

```csharp
public static void AddMenuItemsForType(UIElements.DropdownMenu menu,
IEnumerable<T> targets);
```

## Declaration

```csharp
public static void AddMenuItemsForType(UIElements.DropdownMenu menu,
Type type,
IEnumerable<Object> targets,
string submenu);
```

### Parameters

| Parameter | Description |
| --- | --- |
| menu | The context menu to add all [MenuItem](MenuItem.md) for a specific type to. |
| targets | The target objects for the menu items. |
| type | The object type to search for when collecting context menu items. |
| submenu | Optional name of the submenu category to filter results by. |

### Description

Adds all [MenuItem](MenuItem.md) of a specific type to the Scene view context menu.

```csharp
using UnityEditor;
using UnityEditor.Actions;
using UnityEditor.Overlays;
using UnityEngine;
using UnityEngine.UIElements;

[Overlay(typeof(SceneView), "Context Menu Example", defaultDisplay = true)]
class ContextMenuExample : Overlay
{
    [MenuItem("CONTEXT/Transform/Print Selected")]
    static void Init(MenuCommand cmd)
    {
        Debug.Log($"Selected transforms: {cmd.context}");
    }

    static void PopulateMenuItems(ContextualMenuPopulateEvent evt)
    {
        ContextMenuUtility.AddMenuItemsForType(evt.menu, typeof(Transform), Selection.transforms);
    }

    public override VisualElement CreatePanelContent()
    {
        var root = new VisualElement();
        ContextualMenuManipulator manipulator = new ContextualMenuManipulator(PopulateMenuItems);
        manipulator.target = root;
        const string text = "Context click here to show the context menu items for the selected Transform components.";
        root.Add(new Label(text));
        root.style.width = 256;
        root.style.height = 128;
        return root;
    }
}
```
