---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseTreeView.SetSelectionById.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseTreeView.SetSelectionById.html"
source_sha256: 2a5fda1425413c5c944e3be854711b7a2d7834208164eb4a43fc439e08c088dc
---

# [BaseTreeView](UIElements.BaseTreeView.md).SetSelectionById

## Declaration

```csharp
public void SetSelectionById(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The item id. |

### Description

Sets the currently selected item by id.

This will also expand the selected item if not expanded already.

---

## Declaration

```csharp
public void SetSelectionById(IEnumerable<int> ids);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ids | The item ids. |

### Description

Sets a collection of selected items by ids.

This will also expand the selected items if not expanded already.
