---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyFlattened.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyFlattened.html"
source_sha256: fb198e61df8d7d147f7b20fdf72aa98798c9463deec3cd93b4bb71c3ef323cc4
---

# HierarchyFlattened

class in
Unity.Hierarchy

/

Implemented in:[UnityEngine.HierarchyCoreModule](UnityEngine.HierarchyCoreModule.md)

## Declaration

```csharp

```

### Description

Represents a read-only array of [HierarchyFlattenedNode](Unity.Hierarchy.HierarchyFlattenedNode.md) over a [Hierarchy](Unity.Hierarchy.Hierarchy.md). Used as an acceleration structure for query purposes.

Querying information about nodes completes much faster than the same methods
on [Hierarchy](Unity.Hierarchy.Hierarchy.md) because they are stored during the updates.

### Properties

| Property | Description |
| --- | --- |
| [Count](Unity.Hierarchy.HierarchyFlattened.Count.md) | The total number of flattned nodes. |
| [IsCreated](Unity.Hierarchy.HierarchyFlattened.IsCreated.md) | Whether this object is valid and uses memory or not. |
| [this[int]](Unity.Hierarchy.HierarchyFlattened.Index_operator.md) | Gets the HierarchyFlattenedNode at a specified index. |
| [UpdateNeeded](Unity.Hierarchy.HierarchyFlattened.UpdateNeeded.md) | Determines if the flattened hierarchy needs an update. |
| [Updating](Unity.Hierarchy.HierarchyFlattened.Updating.md) | Whether the flattened hierarchy is currently updating. |

### Constructors

| Constructor | Description |
| --- | --- |
| [HierarchyFlattened](Unity.Hierarchy.HierarchyFlattened-ctor.md) | Cosntructs a new HierarchyFlattened. |

### Public Methods

| Method | Description |
| --- | --- |
| [AsReadOnlySpan](Unity.Hierarchy.HierarchyFlattened.AsReadOnlySpan.md) | Returns a read-only span of all hierarchy flattened nodes in the hierarchy flattened. |
| [Contains](Unity.Hierarchy.HierarchyFlattened.Contains.md) | Determines if a specified node is in the hierarchy flattened. |
| [Dispose](Unity.Hierarchy.HierarchyFlattened.Dispose.md) | Disposes this object to release its memory. |
| [EnumerateChildren](Unity.Hierarchy.HierarchyFlattened.EnumerateChildren.md) | Gets an enumerable of children HierarchyFlattenedNode for the specified node. |
| [GetChild](Unity.Hierarchy.HierarchyFlattened.GetChild.md) | Gets the child node at the specified index of a hierarchy node. |
| [GetChildIndex](Unity.Hierarchy.HierarchyFlattened.GetChildIndex.md) | Gets the index of a hierarchy node in its parent's children list. |
| [GetChildrenCount](Unity.Hierarchy.HierarchyFlattened.GetChildrenCount.md) | Gets the number of child nodes that a hierarchy node has. |
| [GetChildrenCountRecursive](Unity.Hierarchy.HierarchyFlattened.GetChildrenCountRecursive.md) | Gets the number of child nodes that a hierarchy node has, including children of children. |
| [GetDepth](Unity.Hierarchy.HierarchyFlattened.GetDepth.md) | Determines the depth of a node. |
| [GetEnumerator](Unity.Hierarchy.HierarchyFlattened.GetEnumerator.md) | Gets the HierarchyFlattenedNode enumerator. |
| [GetNextSibling](Unity.Hierarchy.HierarchyFlattened.GetNextSibling.md) | Gets the next sibling of a node. |
| [GetParent](Unity.Hierarchy.HierarchyFlattened.GetParent.md) | Gets the parent of a hierarchy node. |
| [IndexOf](Unity.Hierarchy.HierarchyFlattened.IndexOf.md) | Gets the zero-based index of a specified node. |
| [Update](Unity.Hierarchy.HierarchyFlattened.Update.md) | Updates the flattened hierarchy and requests a rebuild of the list of HierarchyFlattenedNode from the Hierarchy topology. |
| [UpdateIncremental](Unity.Hierarchy.HierarchyFlattened.UpdateIncremental.md) | Updates the flattened hierarchy incrementally. |
| [UpdateIncrementalTimed](Unity.Hierarchy.HierarchyFlattened.UpdateIncrementalTimed.md) | Incrementally updates the flattened hierarchy until a time limit is reached. |
