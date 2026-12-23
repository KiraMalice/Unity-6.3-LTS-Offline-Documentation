---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchySearchFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchySearchFilter.html"
source_sha256: 6f118fcc56f878eee86698e9d1cfe75ec8a704976cf49d980a577ec02633599d
---

# HierarchySearchFilter

struct in
Unity.Hierarchy

/

Implemented in:[UnityEngine.HierarchyCoreModule](UnityEngine.HierarchyCoreModule.md)

## Declaration

```csharp

```

### Description

Encapsulates all data needed to filter a hierarchy.

### Static Properties

| Property | Description |
| --- | --- |
| [Invalid](Unity.Hierarchy.HierarchySearchFilter.Invalid.md) | The default invalid HierarchySearchFilter. This assumes the Hierarchy has a query, but is invalid, so no nodes are shown. |

### Properties

| Property | Description |
| --- | --- |
| [IsValid](Unity.Hierarchy.HierarchySearchFilter.IsValid.md) | Whether the filter is valid and has a name. |
| [Name](Unity.Hierarchy.HierarchySearchFilter.Name.md) | The name of the filter. |
| [NumValue](Unity.Hierarchy.HierarchySearchFilter.NumValue.md) | Filter numerical value. |
| [Op](Unity.Hierarchy.HierarchySearchFilter.Op.md) | The filter search operator. |
| [Value](Unity.Hierarchy.HierarchySearchFilter.Value.md) | The textual value of the filter. |

### Static Methods

| Method | Description |
| --- | --- |
| [ToOp](Unity.Hierarchy.HierarchySearchFilter.ToOp.md) | Converts a textual value to its operator value if possible. |
| [ToString](Unity.Hierarchy.HierarchySearchFilter.ToString.md) | Converts an operator to its textual value. |
