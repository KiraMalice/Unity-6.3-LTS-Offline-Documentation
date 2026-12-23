---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Actions.ContextMenuUtility.AddMenuItemWithContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Actions.ContextMenuUtility.AddMenuItemWithContext.html"
source_sha256: d9f0a0c6e90144df569c3c201bd615c53be100741bc4ea21461aa578a18ee58d
---

# [ContextMenuUtility](Actions.ContextMenuUtility.md).AddMenuItemWithContext

## Declaration

```csharp
public static void AddMenuItemWithContext(UIElements.DropdownMenu menu,
IEnumerable<Object> context,
string menuItemPath,
string contextMenuPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| menu | The Scene view context menu to add a [MenuItem](MenuItem.md) to. |
| context | Target objects for the menu item. |
| menuItemPath | The menu item path that is registered with [MenuItem](MenuItem.md). |
| contextMenuPath | The menu item path to display in the Scene view context menu. |

### Description

Adds a [MenuItem](MenuItem.md) to the Scene view context menu.
