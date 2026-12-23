---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchySearchQueryDescriptor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchySearchQueryDescriptor.html"
source_sha256: d67bbaed692b97d8446a3f7ef96f38a59bfea55a991052c1ce455f2a1f6dd535
---

# HierarchySearchQueryDescriptor

class in
Unity.Hierarchy

/

Implemented in:[UnityEngine.HierarchyCoreModule](UnityEngine.HierarchyCoreModule.md)

## Declaration

```csharp

```

### Description

Encapsulates all the query filters and text values that are used to filter a hierarchy.

### Static Properties

| Property | Description |
| --- | --- |
| [Empty](Unity.Hierarchy.HierarchySearchQueryDescriptor.Empty.md) | The default empty query. |
| [InvalidQuery](Unity.Hierarchy.HierarchySearchQueryDescriptor.InvalidQuery.md) | The default invalid query. |

### Properties

| Property | Description |
| --- | --- |
| [Filters](Unity.Hierarchy.HierarchySearchQueryDescriptor.Filters.md) | User-defined filters. Filters are in this form [filterName][operator][filterValue]. For example: t:Light. Each of these filters can be used by a NodeHandler to filter according to domain-specific characteristics. |
| [Invalid](Unity.Hierarchy.HierarchySearchQueryDescriptor.Invalid.md) | Whether the query invalid. An invalid query yields no node. |
| [IsEmpty](Unity.Hierarchy.HierarchySearchQueryDescriptor.IsEmpty.md) | Whether the query is empty. |
| [IsSystemOnlyQuery](Unity.Hierarchy.HierarchySearchQueryDescriptor.IsSystemOnlyQuery.md) | Whether the query uses system filters. This means NodeHandlers won't be called for filtering. |
| [IsValid](Unity.Hierarchy.HierarchySearchQueryDescriptor.IsValid.md) | Whether the query is valid. |
| [Query](Unity.Hierarchy.HierarchySearchQueryDescriptor.Query.md) | Get the query built from all the filter and text values. |
| [Strict](Unity.Hierarchy.HierarchySearchQueryDescriptor.Strict.md) | Whether the query is evaluated strictly. This means that if any filters are invalid, then the whole query is invalid. |
| [SystemFilters](Unity.Hierarchy.HierarchySearchQueryDescriptor.SystemFilters.md) | The filters used by the hierarchy. Filters are in this form: [filterName][operator][filterValue]. For example: nodetype:gameobject. These filters are global to all NodeHandlers. |
| [TextValues](Unity.Hierarchy.HierarchySearchQueryDescriptor.TextValues.md) | All textual values. For example: "cube" |

### Constructors

| Constructor | Description |
| --- | --- |
| [HierarchySearchQueryDescriptor](Unity.Hierarchy.HierarchySearchQueryDescriptor-ctor.md) | The constructor for a query. |

### Public Methods

| Method | Description |
| --- | --- |
| [ToString](Unity.Hierarchy.HierarchySearchQueryDescriptor.ToString.md) | Converts the query to textual form. A textual query is of the form: <All system Filters> <All user filters> <All textual values>. |
