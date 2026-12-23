---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseTreeView.SetSelectionByIdWithoutNotify.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseTreeView.SetSelectionByIdWithoutNotify.html"
source_sha256: f3fc0dbeadef59ee35d5189653401c1158e0a96b81bd40d0c17123683a260438
---

# [BaseTreeView](UIElements.BaseTreeView.md).SetSelectionByIdWithoutNotify

## Declaration

```csharp
public void SetSelectionByIdWithoutNotify(IEnumerable<int> ids);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ids | The item ids. |

### Description

Sets a collection of selected items by id, without triggering a selection change callback.

This will also expand the selected items if not expanded already.
