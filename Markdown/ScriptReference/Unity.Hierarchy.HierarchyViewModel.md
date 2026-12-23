---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.html"
source_sha256: ed944aa14fdebb198060f2738e9fd3c4604648071203365fe68e792d7d448c08
---

# HierarchyViewModel

class in
Unity.Hierarchy

/

Implemented in:[UnityEngine.HierarchyCoreModule](UnityEngine.HierarchyCoreModule.md)

## Declaration

```csharp

```

### Description

A hierarchy view model is a read-only filtering view of a [HierarchyFlattened](Unity.Hierarchy.HierarchyFlattened.md).

### Properties

| Property | Description |
| --- | --- |
| [Count](Unity.Hierarchy.HierarchyViewModel.Count.md) | The total number of nodes. |
| [Filtering](Unity.Hierarchy.HierarchyViewModel.Filtering.md) | Whether the hierarchy view model is currently filtering nodes. |
| [IsCreated](Unity.Hierarchy.HierarchyViewModel.IsCreated.md) | Whether this object is valid and uses memory. |
| [this[int]](Unity.Hierarchy.HierarchyViewModel.Index_operator.md) | Gets the HierarchyNode at a specified index. |
| [UpdateNeeded](Unity.Hierarchy.HierarchyViewModel.UpdateNeeded.md) | Whether the hierarchy view model requires an update. |
| [Updating](Unity.Hierarchy.HierarchyViewModel.Updating.md) | Whether the hierarchy view model is currently updating. |

### Constructors

| Constructor | Description |
| --- | --- |
| [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel-ctor.md) | Cosntructs a new HierarchyViewModel. |

### Public Methods

| Method | Description |
| --- | --- |
| [AsReadOnlySpan](Unity.Hierarchy.HierarchyViewModel.AsReadOnlySpan.md) | Returns a read-only span of all hierarchy nodes in the view model. |
| [BeginFlagsChange](Unity.Hierarchy.HierarchyViewModel.BeginFlagsChange.md) | Begins a batch of flags changes. |
| [ClearFlags](Unity.Hierarchy.HierarchyViewModel.ClearFlags.md) | Clears the specified flags on all hierarchy nodes. |
| [ClearFlagsRecursive](Unity.Hierarchy.HierarchyViewModel.ClearFlagsRecursive.md) | Clears the specified flags recursively on the hierarchy node. |
| [Contains](Unity.Hierarchy.HierarchyViewModel.Contains.md) | Determines if a specified node is in the hierarchy view model. |
| [Dispose](Unity.Hierarchy.HierarchyViewModel.Dispose.md) | Disposes this object and releases its memory. |
| [DoesNotHaveAllFlags](Unity.Hierarchy.HierarchyViewModel.DoesNotHaveAllFlags.md) | Gets whether or not all of the specified flags are not set on any hierarchy node. |
| [DoesNotHaveAllFlagsCount](Unity.Hierarchy.HierarchyViewModel.DoesNotHaveAllFlagsCount.md) | Gets the number of nodes that do not have all of the specified flags set. |
| [DoesNotHaveAnyFlags](Unity.Hierarchy.HierarchyViewModel.DoesNotHaveAnyFlags.md) | Gets whether or not any of the specified flags are not set on any hierarchy node. |
| [DoesNotHaveAnyFlagsCount](Unity.Hierarchy.HierarchyViewModel.DoesNotHaveAnyFlagsCount.md) | Gets the number of nodes that do not have any of the specified flags set. |
| [EndFlagsChange](Unity.Hierarchy.HierarchyViewModel.EndFlagsChange.md) | Ends a batch of flags changes. |
| [EndFlagsChangeWithoutNotify](Unity.Hierarchy.HierarchyViewModel.EndFlagsChangeWithoutNotify.md) | Ends a batch of flags changes without notifying listeners. |
| [EnumerateNodesWithAllFlags](Unity.Hierarchy.HierarchyViewModel.EnumerateNodesWithAllFlags.md) | Gets an enumerable of all hierarchy nodes that have all of the specified flags set. |
| [EnumerateNodesWithAnyFlags](Unity.Hierarchy.HierarchyViewModel.EnumerateNodesWithAnyFlags.md) | Gets an enumerable of all hierarchy nodes that have any of the specified flags set. |
| [EnumerateNodesWithoutAllFlags](Unity.Hierarchy.HierarchyViewModel.EnumerateNodesWithoutAllFlags.md) | Gets an enumerable of all hierarchy nodes that do not have all of the specified flags set. |
| [EnumerateNodesWithoutAnyFlags](Unity.Hierarchy.HierarchyViewModel.EnumerateNodesWithoutAnyFlags.md) | Gets an enumerable of all hierarchy nodes that do not have any of the specified flags set. |
| [GetChild](Unity.Hierarchy.HierarchyViewModel.GetChild.md) | Gets the child node at the specified index of a hierarchy node. |
| [GetChildIndex](Unity.Hierarchy.HierarchyViewModel.GetChildIndex.md) | Gets the index of a hierarchy node in its parent's children list. |
| [GetChildrenCount](Unity.Hierarchy.HierarchyViewModel.GetChildrenCount.md) | Gets the number of child nodes that a hierarchy node has. |
| [GetChildrenCountRecursive](Unity.Hierarchy.HierarchyViewModel.GetChildrenCountRecursive.md) | Gets the number of child nodes that a hierarchy node has, including children of children. |
| [GetDepth](Unity.Hierarchy.HierarchyViewModel.GetDepth.md) | Determines the depth of a node. |
| [GetEnumerator](Unity.Hierarchy.HierarchyViewModel.GetEnumerator.md) | Gets the HierarchyNode enumerator. |
| [GetFlags](Unity.Hierarchy.HierarchyViewModel.GetFlags.md) | Gets all the flags set on a given hierarchy node. |
| [GetIndicesWithAllFlags](Unity.Hierarchy.HierarchyViewModel.GetIndicesWithAllFlags.md) | Gets the indices for all hierarchy nodes that have all of the specified flags set. |
| [GetIndicesWithAnyFlags](Unity.Hierarchy.HierarchyViewModel.GetIndicesWithAnyFlags.md) | Gets the indices for all hierarchy nodes that have any of the specified flags set. |
| [GetIndicesWithoutAllFlags](Unity.Hierarchy.HierarchyViewModel.GetIndicesWithoutAllFlags.md) | Gets the indices of all hierarchy nodes that do not have all of the specified flags set. |
| [GetIndicesWithoutAnyFlags](Unity.Hierarchy.HierarchyViewModel.GetIndicesWithoutAnyFlags.md) | Gets the indices of all hierarchy nodes that do not have any of the specified flags set. |
| [GetNextSibling](Unity.Hierarchy.HierarchyViewModel.GetNextSibling.md) | Gets the next sibling of a node. |
| [GetNodesWithAllFlags](Unity.Hierarchy.HierarchyViewModel.GetNodesWithAllFlags.md) | Gets all hierarchy nodes that have all of the specified flags set. |
| [GetNodesWithAnyFlags](Unity.Hierarchy.HierarchyViewModel.GetNodesWithAnyFlags.md) | Gets all hierarchy nodes that have any of the specified flags set. |
| [GetNodesWithoutAllFlags](Unity.Hierarchy.HierarchyViewModel.GetNodesWithoutAllFlags.md) | Gets all hierarchy nodes that do not have all of the specified flags set. |
| [GetNodesWithoutAnyFlags](Unity.Hierarchy.HierarchyViewModel.GetNodesWithoutAnyFlags.md) | Gets all hierarchy nodes that do not have any of the specified flags set. |
| [GetParent](Unity.Hierarchy.HierarchyViewModel.GetParent.md) | Gets the parent of a hierarchy node. |
| [GetRoot](Unity.Hierarchy.HierarchyViewModel.GetRoot.md) | Gets the root node of the hierarchy view model. |
| [HasAllFlags](Unity.Hierarchy.HierarchyViewModel.HasAllFlags.md) | Gets whether or not all of the specified flags are set on any hierarchy node. |
| [HasAllFlagsCount](Unity.Hierarchy.HierarchyViewModel.HasAllFlagsCount.md) | Gets the number of nodes that have all of the specified flags set. |
| [HasAnyFlags](Unity.Hierarchy.HierarchyViewModel.HasAnyFlags.md) | Gets whether or not any of the specified flags are set on any hierarchy node. |
| [HasAnyFlagsCount](Unity.Hierarchy.HierarchyViewModel.HasAnyFlagsCount.md) | Gets the number of nodes that have any of the specified flags set. |
| [IndexOf](Unity.Hierarchy.HierarchyViewModel.IndexOf.md) | Gets the zero-based index of a specified node. |
| [SetFlags](Unity.Hierarchy.HierarchyViewModel.SetFlags.md) | Sets the specified flags on all hierarchy nodes. |
| [SetFlagsRecursive](Unity.Hierarchy.HierarchyViewModel.SetFlagsRecursive.md) | Sets the specified flags recursively on the hierarchy node. |
| [SetQuery](Unity.Hierarchy.HierarchyViewModel.SetQuery.md) | Sets the search query. |
| [SetRoot](Unity.Hierarchy.HierarchyViewModel.SetRoot.md) | Sets the root of the hierarchy view model. |
| [ToggleFlags](Unity.Hierarchy.HierarchyViewModel.ToggleFlags.md) | Toggles the specified flags on all hierarchy nodes. |
| [ToggleFlagsRecursive](Unity.Hierarchy.HierarchyViewModel.ToggleFlagsRecursive.md) | Toggles the specified flags recursively on the hierarchy node. |
| [Update](Unity.Hierarchy.HierarchyViewModel.Update.md) | Updates the hierarchy view model and requests a rebuild of the list of HierarchyNode that filters the HierarchyFlattened. |
| [UpdateIncremental](Unity.Hierarchy.HierarchyViewModel.UpdateIncremental.md) | Updates the hierarchy view model incrementally. |
| [UpdateIncrementalTimed](Unity.Hierarchy.HierarchyViewModel.UpdateIncrementalTimed.md) | Updates the hierarchy view model incrementally until a time limit is reached. |

### Events

| Event | Description |
| --- | --- |
| [FlagsChanged](Unity.Hierarchy.HierarchyViewModel.FlagsChanged.md) | Event that is invoked when flags on hierarchy nodes are changed. |

### Delegates

| Delegate | Description |
| --- | --- |
| [FlagsChangedEventHandler](Unity.Hierarchy.HierarchyViewModel.FlagsChangedEventHandler.md) | Delegate that is invoked when flags on hierarchy nodes are changed. |
