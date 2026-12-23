---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.CanMultiSelect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.CanMultiSelect.html"
source_sha256: bb77567d06f55289324f9b0fe3610edab8f5d7cfd1c1b973d3b4a8307fa665da
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).CanMultiSelect

## Declaration

```csharp
protected bool CanMultiSelect(TreeViewItem<TIdentifier> item);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | Can this item be part of a multiselection. |

### Description

Override this method to control whether the item can be part of a multiselection.

Default behavior: returns true.
