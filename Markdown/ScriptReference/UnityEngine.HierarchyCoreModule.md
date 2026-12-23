---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEngine.HierarchyCoreModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEngine.HierarchyCoreModule.html"
source_sha256: d365e165771d1d43351f6f4549962a5f90e92705db95bec2ad14ad220ad4cdfd
---

# UnityEngine.HierarchyCoreModule

## Declaration

```csharp

```

### Description

Module that contains a high-performance hierarchy container.

### Classes

| Class | Description |
| --- | --- |
| [Hierarchy](Unity.Hierarchy.Hierarchy.md) | Represents a tree-like container of nodes. |
| [HierarchyCommandList](Unity.Hierarchy.HierarchyCommandList.md) | Represents a list of commands that modify a hierarchy. |
| [HierarchyFlattened](Unity.Hierarchy.HierarchyFlattened.md) | Represents a read-only array of HierarchyFlattenedNode over a Hierarchy. Used as an acceleration structure for query purposes. |
| [HierarchyNodeTypeHandlerBase](Unity.Hierarchy.HierarchyNodeTypeHandlerBase.md) | Provides a base class for hierarchy node type handlers. |
| [HierarchySearchQueryDescriptor](Unity.Hierarchy.HierarchySearchQueryDescriptor.md) | Encapsulates all the query filters and text values that are used to filter a hierarchy. |
| [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md) | A hierarchy view model is a read-only filtering view of a HierarchyFlattened. |

### Structs

| Struct | Description |
| --- | --- |
| [HierarchyFlattenedChildrenEnumerable](Unity.Hierarchy.HierarchyFlattenedChildrenEnumerable.md) | Represents an enumerable over the children of an HierarchyNode. |
| [HierarchyFlattenedNode](Unity.Hierarchy.HierarchyFlattenedNode.md) | Represents a flattened hierarchy node. |
| [HierarchyNode](Unity.Hierarchy.HierarchyNode.md) | Represents a hierarchy node. |
| [HierarchyNodeChildren](Unity.Hierarchy.HierarchyNodeChildren.md) | A read-only collection of a hierarchy node's children. |
| [HierarchyNodeMapUnmanaged<T0>](Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.md) | Represents a collection of HierarchyNode and values of type T with O(1) access time. |
| [HierarchyNodeType](Unity.Hierarchy.HierarchyNodeType.md) | Type descriptor for a node in Hierarchy. Corresponds to the NodeType of the HierarchyNodeHandler. |
| [HierarchyNodeTypeHandlerBaseEnumerable](Unity.Hierarchy.HierarchyNodeTypeHandlerBaseEnumerable.md) | A read-only collection of hierarchy node type handler base. |
| [HierarchyPropertyDescriptor](Unity.Hierarchy.HierarchyPropertyDescriptor.md) | Describes the type and size of a Hierarchy Property. |
| [HierarchyPropertyString](Unity.Hierarchy.HierarchyPropertyString.md) | Provides access to string property data. |
| [HierarchyPropertyUnmanaged<T0>](Unity.Hierarchy.HierarchyPropertyUnmanaged_1.md) | Provides strongly typed access to unmanaged property data. |
| [HierarchySearchFilter](Unity.Hierarchy.HierarchySearchFilter.md) | Encapsulates all data needed to filter a hierarchy. |
| [HierarchyViewModelNodesEnumerable](Unity.Hierarchy.HierarchyViewModelNodesEnumerable.md) | Represent an enumerable of HierarchyNode with specific HierarchyNodeFlags. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [HierarchyNodeFlags](Unity.Hierarchy.HierarchyNodeFlags.md) | Bit flags used to describe the state of a hierarchy node. |
| [HierarchyPropertyStorageType](Unity.Hierarchy.HierarchyPropertyStorageType.md) | Describes how property values of a specific property are stored in memory. |
| [HierarchySearchFilterOperator](Unity.Hierarchy.HierarchySearchFilterOperator.md) | Represents options for search filter operators. A colon (:) is the "contains" operator. A "-" is a "not" operator. |
| [HierarchyTraversalDirection](Unity.Hierarchy.HierarchyTraversalDirection.md) | Direction of traversal operation. |
