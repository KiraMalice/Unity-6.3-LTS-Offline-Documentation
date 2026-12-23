---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Actions.ContextMenuUtility.AddClipboardEntriesTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Actions.ContextMenuUtility.AddClipboardEntriesTo.html"
source_sha256: 9b185a20bffced2cb0bbba7d57a7b6a0101f27aae962e10e7c77a6f70d40c895
---

# [ContextMenuUtility](Actions.ContextMenuUtility.md).AddClipboardEntriesTo

## Declaration

```csharp
public static void AddClipboardEntriesTo(UIElements.DropdownMenu menu);
```

## Declaration

```csharp
public static void AddClipboardEntriesTo(UIElements.DropdownMenu menu,
bool cutEnabled,
bool copyEnabled,
bool pasteEnabled,
bool duplicateEnabled,
bool deleteEnabled);
```

### Parameters

| Parameter | Description |
| --- | --- |
| menu | The Scene view context menu to add a clipboard operations to. |
| cutEnabled | Whether to enable the Cut operation in the Scene view context menu. When Cut is disabled, it is greyed out in the Scene view context menu. |
| copyEnabled | Whether to enable the Copy operation in the Scene view context menu. If Copy is disabled, it is greyed out in the Scene view context menu. |
| pasteEnabled | Whether to enable the Paste operation in the Scene view context menu. If Paste is disabled, it is greyed out in the Scene view context menu. |
| duplicateEnabled | Whether to enable the Duplicate operation in the Scene view context menu. If Duplicate is disabled, it is greyed out in the Scene view context menu. |
| deleteEnabled | Whether to enable the Delete operation in the Scene view context menu. If Delete is disabled, it is greyed out in the Scene view context menu. |

### Description

Adds clipboard operations to the Scene view context menu.

By default, the Cut, Copy, Duplicate, and Delete operations are greyed out in the Scene view context menu if you do not have a GameObject selected in the Scene. The Paste operation is greyed out if the clipboard is empty. The method overload provides additional control over whether these operations are greyed out.
