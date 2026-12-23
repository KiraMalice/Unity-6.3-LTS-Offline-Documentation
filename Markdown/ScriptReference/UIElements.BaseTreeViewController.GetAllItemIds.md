---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseTreeViewController.GetAllItemIds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseTreeViewController.GetAllItemIds.html"
source_sha256: b859fd7b3796d6ac0c4a0aa1c4f99015a3f47ca40ab1c515fa2dac82bdda7e2c
---

# [BaseTreeViewController](UIElements.BaseTreeViewController.md).GetAllItemIds

## Declaration

```csharp
public IEnumerable<int> GetAllItemIds(IEnumerable<int> rootIds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rootIds | Root IDs to start from. If null, will use the tree root ids. |

### Returns

**IEnumerable<int>**
All items IDs in the tree, starting from the specified IDs.

### Description

Returns all item IDs that can be found in the tree, optionally specifying root IDs from where to start.
