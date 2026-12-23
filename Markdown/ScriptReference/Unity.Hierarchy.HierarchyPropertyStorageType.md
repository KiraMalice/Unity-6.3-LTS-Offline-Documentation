---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyPropertyStorageType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyPropertyStorageType.html"
source_sha256: fe640fafc347321b9f2a509bdb7f4522bc51030bf56647d2c5abb9b9e9c99d1e
---

# HierarchyPropertyStorageType

enumeration

## Declaration

```csharp

```

### Description

Describes how property values of a specific property are stored in memory.

### Properties

| Property | Description |
| --- | --- |
| [Sparse](Unity.Hierarchy.HierarchyPropertyStorageType.Sparse.md) | The property is stored in a sparse array. In a sparse array, memory is allocated for each node regardless if the node has a value for the property or not. |
| [Dense](Unity.Hierarchy.HierarchyPropertyStorageType.Dense.md) | The property is stored in a compact array of values. In a dense array, memory is allocated for a node only if the node has a value for the property. |
| [Blob](Unity.Hierarchy.HierarchyPropertyStorageType.Blob.md) | The property is stored as a binary blob. |
| [Default](Unity.Hierarchy.HierarchyPropertyStorageType.Default.md) | The property is stored in the default storage type. Dense is the default storage type. |
