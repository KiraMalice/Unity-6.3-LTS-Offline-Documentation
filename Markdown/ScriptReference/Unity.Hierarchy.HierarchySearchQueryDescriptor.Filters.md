---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchySearchQueryDescriptor.Filters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchySearchQueryDescriptor.Filters.html"
source_sha256: 871d362fb198c1cc6f02d8df2aeb0b5f060729ab824f6fa6596063e92bd9f36a
---

# [HierarchySearchQueryDescriptor](Unity.Hierarchy.HierarchySearchQueryDescriptor.md).Filters

## Declaration

```csharp
public HierarchySearchFilter[] Filters;
```

### Description

User-defined filters. Filters are in this form `[filterName][operator][filterValue]`. For example: `t:Light`. Each of these filters can be used by a NodeHandler to filter according to domain-specific characteristics.
