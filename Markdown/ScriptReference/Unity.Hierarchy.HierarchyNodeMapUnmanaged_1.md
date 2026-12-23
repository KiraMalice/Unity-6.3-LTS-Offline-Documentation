---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.html"
source_sha256: cfc7d2fe917c775d41ee0fd40b2aca522662aa76c7762cc467fd229440f1fbbe
---

# HierarchyNodeMapUnmanaged<T0>

struct in
Unity.Hierarchy

/

Implemented in:[UnityEngine.HierarchyCoreModule](UnityEngine.HierarchyCoreModule.md)

## Declaration

```csharp

```

### Description

Represents a collection of [HierarchyNode](Unity.Hierarchy.HierarchyNode.md) and values of type `T` with O(1) access time.

### Properties

| Property | Description |
| --- | --- |
| [Capacity](Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.Capacity.md) | The number of elements that can be contained in the HierarchyNodeMapUnmanaged\_1 without resizing. |
| [Count](Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.Count.md) | The number of elements contained in the HierarchyNodeMapUnmanaged\_1. |
| [IsCreated](Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.IsCreated.md) | Whether or not this object is valid and uses memory. |
| [this[HierarchyNode]](Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.Index_operator.md) | Gets or sets the value associated with the specified HierarchyNode. |

### Constructors

| Constructor | Description |
| --- | --- |
| [HierarchyNodeMapUnmanaged\_1](Unity.Hierarchy.HierarchyNodeMapUnmanaged_1-ctor.md) | Constructs a new HierarchyNodeMapUnmanaged\_1. |

### Public Methods

| Method | Description |
| --- | --- |
| [Add](Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.Add.md) | Adds the specified HierarchyNode and value to the HierarchyNodeMapUnmanaged\_1. |
| [AddNoResize](Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.AddNoResize.md) | Adds the specified HierarchyNode and value to the HierarchyNodeMapUnmanaged\_1 without increasing capacity. |
| [Clear](Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.Clear.md) | Removes all HierarchyNode and values from the HierarchyNodeMapUnmanaged\_1. |
| [ContainsKey](Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.ContainsKey.md) | Determine whether or not the HierarchyNodeMapUnmanaged\_1 contains the specified HierarchyNode. |
| [Dispose](Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.Dispose.md) | Dispose this object and release its memory. |
| [Remove](Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.Remove.md) | Removes the value with the specified HierarchyNode from the HierarchyNodeMapUnmanaged\_1. |
| [Reserve](Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.Reserve.md) | Reserve enough memory to contain the specified number of elements. |
| [TryAdd](Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.TryAdd.md) | Attempts to add the specified HierarchyNode and value to the HierarchyNodeMapUnmanaged\_1. |
| [TryAddNoResize](Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.TryAddNoResize.md) | Attempts to add the specified HierarchyNode and value to the HierarchyNodeMapUnmanaged\_1 without increasing capacity. |
| [TryGetValue](Unity.Hierarchy.HierarchyNodeMapUnmanaged_1.TryGetValue.md) | Gets the value associated with the specified HierarchyNode. |
