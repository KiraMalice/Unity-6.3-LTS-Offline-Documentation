---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.SetExpanded.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.SetExpanded.html"
source_sha256: f10b0e1c827c571740bf3da489df747f7f1302846d17cff5247d7648c0976834
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).SetExpanded

## Declaration

```csharp
public bool SetExpanded(TIdentifier id,
bool expanded);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | TreeViewItem ID. |
| expanded | True expands item. False collapses item. |

### Returns

**bool**
True if item changed expanded state, false if item already had the `expanded` state.

### Description

Set a single TreeViewItem to be expanded or collapsed.

---

## Declaration

```csharp
public void SetExpanded(IList<TIdentifier> ids);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ids | List of item IDs that should be expanded. |

### Description

Set the current expanded TreeViewItems of the TreeView. This will overwrite the previous expanded state.
