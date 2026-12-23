---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyCommandList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyCommandList.html"
source_sha256: 9a18d555487ba33424be6714a762258779c1ada6f3179011345daf8acf531c5f
---

# HierarchyCommandList

class in
Unity.Hierarchy

/

Implemented in:[UnityEngine.HierarchyCoreModule](UnityEngine.HierarchyCoreModule.md)

## Declaration

```csharp

```

### Description

Represents a list of commands that modify a hierarchy.

### Properties

| Property | Description |
| --- | --- |
| [Capacity](Unity.Hierarchy.HierarchyCommandList.Capacity.md) | The capacity in bytes for storing commands in the command list. |
| [IsCreated](Unity.Hierarchy.HierarchyCommandList.IsCreated.md) | Determines if this object is valid and uses memory. |
| [IsEmpty](Unity.Hierarchy.HierarchyCommandList.IsEmpty.md) | Determines if the command list is empty. |
| [IsExecuting](Unity.Hierarchy.HierarchyCommandList.IsExecuting.md) | Determines if the command list is currently executing. |
| [Size](Unity.Hierarchy.HierarchyCommandList.Size.md) | The current size in bytes used by commands in the command list. |

### Constructors

| Constructor | Description |
| --- | --- |
| [HierarchyCommandList](Unity.Hierarchy.HierarchyCommandList-ctor.md) | Constructs a new HierarchyCommandList. |

### Public Methods

| Method | Description |
| --- | --- |
| [Add](Unity.Hierarchy.HierarchyCommandList.Add.md) | Adds a new node that has a specified parent node to the hierarchy. |
| [Clear](Unity.Hierarchy.HierarchyCommandList.Clear.md) | Clears all commands from the command list. |
| [ClearProperty](Unity.Hierarchy.HierarchyCommandList.ClearProperty.md) | Clears a property value for the specified hierarchy node. |
| [Dispose](Unity.Hierarchy.HierarchyCommandList.Dispose.md) | Disposes the command list and releases its memory. |
| [Execute](Unity.Hierarchy.HierarchyCommandList.Execute.md) | Executes all the commands in the hierarchy command list. |
| [ExecuteIncremental](Unity.Hierarchy.HierarchyCommandList.ExecuteIncremental.md) | Executes one command from the hierarchy command list. |
| [ExecuteIncrementalTimed](Unity.Hierarchy.HierarchyCommandList.ExecuteIncrementalTimed.md) | Executes commands from the hierarchy command list until a time limit is reached. |
| [Remove](Unity.Hierarchy.HierarchyCommandList.Remove.md) | Removes a node from the hierarchy. |
| [RemoveChildren](Unity.Hierarchy.HierarchyCommandList.RemoveChildren.md) | Recursively removes all children of a node. |
| [Reserve](Unity.Hierarchy.HierarchyCommandList.Reserve.md) | Reserves memory for nodes to use. Use this to avoid memory allocation hits when you add batches of nodes. |
| [SetChildrenNeedsSorting](Unity.Hierarchy.HierarchyCommandList.SetChildrenNeedsSorting.md) | Marks a hierarchy node as requiring sorting of its children in the next sorting operation. |
| [SetDirty](Unity.Hierarchy.HierarchyCommandList.SetDirty.md) | Force an update of the hierarchy, even if no changes are pending. |
| [SetName](Unity.Hierarchy.HierarchyCommandList.SetName.md) | Sets a name for a hierarchy node. |
| [SetParent](Unity.Hierarchy.HierarchyCommandList.SetParent.md) | Sets the parent node of a hierarchy node. |
| [SetProperty](Unity.Hierarchy.HierarchyCommandList.SetProperty.md) | Sets a value for a property of a hierarchy node. |
| [SetSortIndex](Unity.Hierarchy.HierarchyCommandList.SetSortIndex.md) | Sets the sorting index for a hierarchy node. |
| [SortChildren](Unity.Hierarchy.HierarchyCommandList.SortChildren.md) | Sorts the child nodes of a hierarchy node by their sort index. |
| [SortChildrenRecursive](Unity.Hierarchy.HierarchyCommandList.SortChildrenRecursive.md) | Recursively sorts the child nodes of a hierarchy node by their sort index. |
