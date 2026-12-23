---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseTreeViewController.GetIndexForId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseTreeViewController.GetIndexForId.html"
source_sha256: 4a3fd58af46496848061cfe9cddfc9aa295cf80ba00d399480bdd5c9f8b2139b
---

# [BaseTreeViewController](UIElements.BaseTreeViewController.md).GetIndexForId

## Declaration

```csharp
public int GetIndexForId(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The ID of the item to look for. |

### Returns

**int**
The index of the item in the expanded items source. Returns -1 if the item is not visible.

### Description

Returns the index in the source of the item, by ID.
