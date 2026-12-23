---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.SetExpandedRecursive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.SetExpandedRecursive.html"
source_sha256: 527e7c53aab9334103e0e996b6dc743ecbdff690f8adc8e4d7914bc9a523ca3a
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).SetExpandedRecursive

## Declaration

```csharp
public void SetExpandedRecursive(TIdentifier id,
bool expanded);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | TreeViewItem ID. |
| expanded | Expanded state: true expands, false collapses. |

### Description

Expand or collapse all items under item with id.

This is also used internally when Alt/Option + clicking an foldout arrow of an item to expand/collapse the entire sub-tree under this item.
