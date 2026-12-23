---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.EditorTool.PopulateMenu.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.EditorTool.PopulateMenu.html"
source_sha256: c0465363d96ef687723d20d66ce84247ee0d9e2fcb9211b1d788da77f16d030c
---

# [EditorTool](EditorTools.EditorTool.md).PopulateMenu

## Declaration

```csharp
public void PopulateMenu(UIElements.DropdownMenu menu);
```

### Parameters

| Parameter | Description |
| --- | --- |
| menu | The Scene view context menu to add menu items to. |

### Description

Adds menu items to Scene view context menu.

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
