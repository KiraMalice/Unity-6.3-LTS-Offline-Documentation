---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchySearchQueryDescriptor.SystemFilters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchySearchQueryDescriptor.SystemFilters.html"
source_sha256: 589f243bd6f867f248636f9d6002c78d9cff8e1554ff9e0908c7995b57292ec8
---

# [HierarchySearchQueryDescriptor](Unity.Hierarchy.HierarchySearchQueryDescriptor.md).SystemFilters

## Declaration

```csharp
public HierarchySearchFilter[] SystemFilters;
```

### Description

The filters used by the hierarchy. Filters are in this form: `[filterName][operator][filterValue]`. For example: `nodetype:gameobject`. These filters are global to all NodeHandlers.
