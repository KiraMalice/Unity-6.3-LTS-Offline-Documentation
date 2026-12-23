---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.Hierarchy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.Hierarchy.html"
source_sha256: 259b37d30e115e1fc4676d51be4f5df1fb5174b4a80bb39166efe97bfae24c5f
---

# Hierarchy

class in
Unity.Hierarchy

/

Implemented in:[UnityEngine.HierarchyCoreModule](UnityEngine.HierarchyCoreModule.md)

## Declaration

```csharp

```

### Description

Represents a tree-like container of nodes.

### Properties

| Property | Description |
| --- | --- |
| [Count](Unity.Hierarchy.Hierarchy.Count.md) | The total number of nodes. |
| [IsCreated](Unity.Hierarchy.Hierarchy.IsCreated.md) | Whether or not this object is valid and uses memory. |
| [Root](Unity.Hierarchy.Hierarchy.Root.md) | The root node. |
| [UpdateNeeded](Unity.Hierarchy.Hierarchy.UpdateNeeded.md) | Whether the hierarchy requires an update. |
| [Updating](Unity.Hierarchy.Hierarchy.Updating.md) | Whether the hierarchy is currently updating. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Hierarchy](Unity.Hierarchy.Hierarchy-ctor.md) | Constructs a new Hierarchy. |

### Public Methods

| Method | Description |
| --- | --- |
| [Add](Unity.Hierarchy.Hierarchy.Add.md) | Adds a new node that has a specified parent node to the hierarchy. |
| [Clear](Unity.Hierarchy.Hierarchy.Clear.md) | Removes all nodes from the hierarchy. |
| [Dispose](Unity.Hierarchy.Hierarchy.Dispose.md) | Dispose this object to release its memory. |
| [DoesChildrenNeedsSorting](Unity.Hierarchy.Hierarchy.DoesChildrenNeedsSorting.md) | Gets whether the child nodes of a hierarchy node need to be sorted. |
| [EnumerateChildren](Unity.Hierarchy.Hierarchy.EnumerateChildren.md) | Gets the child nodes of a hierarchy node. |
| [EnumerateNodeTypeHandlersBase](Unity.Hierarchy.Hierarchy.EnumerateNodeTypeHandlersBase.md) | Enumerates all the node type handlers base that this hierarchy uses. |
| [Exists](Unity.Hierarchy.Hierarchy.Exists.md) | Determines whether a node exists or not. |
| [GetChild](Unity.Hierarchy.Hierarchy.GetChild.md) | Gets the child node at the specified index of a hierarchy node. |
| [GetChildIndex](Unity.Hierarchy.Hierarchy.GetChildIndex.md) | Gets the index of a hierarchy node in its parent's children list. |
| [GetChildren](Unity.Hierarchy.Hierarchy.GetChildren.md) | Gets the child nodes of a hierarchy node. |
| [GetChildrenCount](Unity.Hierarchy.Hierarchy.GetChildrenCount.md) | Gets the number of child nodes that a hierarchy node has. |
| [GetChildrenCountRecursive](Unity.Hierarchy.Hierarchy.GetChildrenCountRecursive.md) | Gets the number of child nodes that a hierarchy node has, including children of children. |
| [GetDepth](Unity.Hierarchy.Hierarchy.GetDepth.md) | Determines the depth of a node. |
| [GetHashCode](Unity.Hierarchy.Hierarchy.GetHashCode.md) | Gets the hash code for the specified hierarchy node. |
| [GetName](Unity.Hierarchy.Hierarchy.GetName.md) | Gets the name of a hierarchy node. |
| [GetNextSibling](Unity.Hierarchy.Hierarchy.GetNextSibling.md) | Gets the next sibling of a node. |
| [GetNodeType](Unity.Hierarchy.Hierarchy.GetNodeType.md) | Gets the type of the specified hierarchy node. |
| [GetNodeTypeHandlerBase](Unity.Hierarchy.Hierarchy.GetNodeTypeHandlerBase.md) | Gets a hierarchy node type handler instance from this hierarchy. |
| [GetOrCreateNodeTypeHandler](Unity.Hierarchy.Hierarchy.GetOrCreateNodeTypeHandler.md) | Get or create a hierarchy node type handler instance for this hierarchy. |
| [GetOrCreatePropertyString](Unity.Hierarchy.Hierarchy.GetOrCreatePropertyString.md) | Creates a string property with a specified name. |
| [GetOrCreatePropertyUnmanaged](Unity.Hierarchy.Hierarchy.GetOrCreatePropertyUnmanaged.md) | Creates an unmanaged property with a specified name. |
| [GetParent](Unity.Hierarchy.Hierarchy.GetParent.md) | Gets the parent of a hierarchy node. |
| [GetPath](Unity.Hierarchy.Hierarchy.GetPath.md) | Gets the path of a hierarchy node. |
| [GetSortIndex](Unity.Hierarchy.Hierarchy.GetSortIndex.md) | Gets the sort index of a hierarchy node. Default is 0. |
| [Remove](Unity.Hierarchy.Hierarchy.Remove.md) | Removes a node from the hierarchy. |
| [RemoveChildren](Unity.Hierarchy.Hierarchy.RemoveChildren.md) | Recursively removes all children of a node. |
| [Reserve](Unity.Hierarchy.Hierarchy.Reserve.md) | Ensures that the hierarchy has enough memory reserved for storing the specified number of nodes. |
| [ReserveChildren](Unity.Hierarchy.Hierarchy.ReserveChildren.md) | Ensures that the hierarchy node has enough memory reserved for storing the specified number of children nodes. |
| [SetChildrenNeedsSorting](Unity.Hierarchy.Hierarchy.SetChildrenNeedsSorting.md) | Marks a hierarchy node as requiring sorting of its children in the next sorting operation. |
| [SetDirty](Unity.Hierarchy.Hierarchy.SetDirty.md) | Force an update of the hierarchy, even if no changes are pending. |
| [SetName](Unity.Hierarchy.Hierarchy.SetName.md) | Sets the name of a hierarchy node. |
| [SetParent](Unity.Hierarchy.Hierarchy.SetParent.md) | Sets the parent of a hierarchy node. |
| [SetSortIndex](Unity.Hierarchy.Hierarchy.SetSortIndex.md) | Sets the sort index of a hierarchy node. |
| [SortChildren](Unity.Hierarchy.Hierarchy.SortChildren.md) | Sorts the child nodes of a hierarchy node according to their sort index. |
| [SortChildrenRecursive](Unity.Hierarchy.Hierarchy.SortChildrenRecursive.md) | Sorts the child nodes of a hierarchy node according to their sort index. |
| [Update](Unity.Hierarchy.Hierarchy.Update.md) | Updates the hierarchy, executing all pending changes in the command list. |
| [UpdateIncremental](Unity.Hierarchy.Hierarchy.UpdateIncremental.md) | Updates the hierarchy incrementally, executing one pending change in the command list. |
| [UpdateIncrementalTimed](Unity.Hierarchy.Hierarchy.UpdateIncrementalTimed.md) | Updates the hierarchy incrementally, executing pending changes in the command list until a time limit is reached. |
