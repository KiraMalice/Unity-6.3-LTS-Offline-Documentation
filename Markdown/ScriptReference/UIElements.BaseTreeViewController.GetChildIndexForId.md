---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseTreeViewController.GetChildIndexForId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseTreeViewController.GetChildIndexForId.html"
source_sha256: 2ba53dadade079471d12b2553c107717bcb65eb625b70fb604e40cc1e9aa4127
---

# [BaseTreeViewController](UIElements.BaseTreeViewController.md).GetChildIndexForId

## Declaration

```csharp
public int GetChildIndexForId(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The item ID. |

### Returns

**int**
The child index under the parent. Returns -1 if the item has no parent or doesn't exist in the tree.

### Description

Gets the child index under the parent of the item with the specified ID.
