---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseTreeViewController.GetParentId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseTreeViewController.GetParentId.html"
source_sha256: 723881c89648da32a39ce531e970dcea1b1e27509ea0bacd02235631d06a88c4
---

# [BaseTreeViewController](UIElements.BaseTreeViewController.md).GetParentId

## Declaration

```csharp
public int GetParentId(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The ID of the item to fetch the parent from. |

### Returns

**int**
The parent ID, or -1 if the item is at the root of the tree.

### Description

Returns the parent ID of an item, by ID.
