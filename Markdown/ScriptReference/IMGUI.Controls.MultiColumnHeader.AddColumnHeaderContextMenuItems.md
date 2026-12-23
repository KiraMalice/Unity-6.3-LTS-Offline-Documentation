---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeader.AddColumnHeaderContextMenuItems.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeader.AddColumnHeaderContextMenuItems.html"
source_sha256: e6e6a7d8a7a6ad4ab026b83cb053b345a1195fd8db6baf67b369c271c2467312
---

# [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md).AddColumnHeaderContextMenuItems

## Declaration

```csharp
protected void AddColumnHeaderContextMenuItems(GenericMenu menu);
```

### Parameters

| Parameter | Description |
| --- | --- |
| menu | Context menu shown. |

### Description

Override this method to extend the default context menu items shown when context clicking the header area.

Call base.AddColumnHeaderContextMenuItems to add the default items. You can use currentColumnIndex to know which column was activated to open the contextual menu.
