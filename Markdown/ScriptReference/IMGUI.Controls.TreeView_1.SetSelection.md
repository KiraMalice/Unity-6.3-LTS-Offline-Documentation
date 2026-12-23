---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.SetSelection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.SetSelection.html"
source_sha256: 36b24241cba25b6f2ced93fe23004ea4bd6f0a25820cadd7d957e5b17b1d1e77
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).SetSelection

## Declaration

```csharp
public void SetSelection(IList<TIdentifier> selectedIDs);
```

## Declaration

```csharp
public void SetSelection(IList<TIdentifier> selectedIDs,
IMGUI.Controls.TreeViewSelectionOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| selectedIDs | TreeViewItem IDs. |
| options | Options for extra logic performed after the selection. See [TreeViewSelectionOptions](IMGUI.Controls.TreeViewSelectionOptions.md). |

### Description

Set the selected items of the TreeView.

Additional resources: [TreeViewSelectionOptions](IMGUI.Controls.TreeViewSelectionOptions.md).
