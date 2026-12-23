---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchySearchFilter.ToOp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchySearchFilter.ToOp.html"
source_sha256: f3826e61db9dd6de8bccf73ed6d8eaf141f8464f4cc400275b55afae9487a63e
---

# [HierarchySearchFilter](Unity.Hierarchy.HierarchySearchFilter.md).ToOp

## Declaration

```csharp
public static Unity.Hierarchy.HierarchySearchFilterOperator ToOp(string op);
```

### Parameters

| Parameter | Description |
| --- | --- |
| op | The textual operator. For example: =, <=, :, and .... |

### Returns

**HierarchySearchFilterOperator**
The `HierarchySearchFilterOperator` that matches the parsed string. For example, this function parses the string "=" and converts it to `HierarchySearchFilterOperator.Equal`.

### Description

Converts a textual value to its operator value if possible.
