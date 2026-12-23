---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.GetChildIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.GetChildIndex.html"
source_sha256: f64caf1028eb73d093fb7ad7b3f6651da2c1363260e386b1ff5597a9da932f0e
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).GetChildIndex

## Declaration

```csharp
public int GetChildIndex(ref Unity.Hierarchy.HierarchyNode node);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |

### Returns

**int**
The node index, or -1 if invalid.

### Description

Gets the index of a hierarchy node in its parent's children list.
