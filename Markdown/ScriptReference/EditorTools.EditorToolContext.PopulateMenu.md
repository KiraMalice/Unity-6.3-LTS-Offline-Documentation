---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.EditorToolContext.PopulateMenu.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.EditorToolContext.PopulateMenu.html"
source_sha256: 412b7ac463d573c59429de4cefd2e98c6588c6158f59492189fef603de04998f
---

# [EditorToolContext](EditorTools.EditorToolContext.md).PopulateMenu

## Declaration

```csharp
public void PopulateMenu(UIElements.DropdownMenu menu);
```

### Parameters

| Parameter | Description |
| --- | --- |
| menu | The Scene view context menu to add menu items to. |

### Description

Adds menu items to the Scene view context menu.

Refer to MenuUtility for utility functions that add menu items to the Scene view context menu.

```csharp
public override void PopulateMenu(DropdownMenu menu)
{
    // Add all clipboard operations to the context menu (Cut, Copy, Paste, Delete, and Duplicate).
    ContextMenuUtility.AddClipboardEntriesTo(menu);

    // Add an item to the context menu using a delegate or an EditorAction.
    menu.AppendAction("Parent Item/Child Item", (item) => Debug.Log("Executed Child Item."));

    // Add an item to the context menu using a predefined MenuItem.
    ContextMenuUtility.AddMenuItem(menu, "GameObject/Move To View");
}
```
