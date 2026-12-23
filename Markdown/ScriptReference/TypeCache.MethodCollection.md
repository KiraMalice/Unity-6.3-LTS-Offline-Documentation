---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TypeCache.MethodCollection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TypeCache.MethodCollection.html"
source_sha256: 575bd841439ce716e2946795d7dfc21d956b8448077cc8b34631b14915049865
---

# MethodCollection

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Represents a read-only collection of MethodInfo and implements an IList interface.

**Note:** All *IList* methods which might alter the collection always throw *NotSupportedException*.

### Properties

| Property | Description |
| --- | --- |
| [Count](TypeCache.MethodCollection.Count.md) | The number of elements in MethodCollection. |
| [IsFixedSize](TypeCache.MethodCollection.IsFixedSize.md) | Whether the MethodCollection is of a fixed size. This property is always set to true. |
| [IsReadOnly](TypeCache.MethodCollection.IsReadOnly.md) | Whether the MethodCollection is read-only. This property is always set to true. |
| [IsSynchronized](TypeCache.MethodCollection.IsSynchronized.md) | Whether the MethodCollection is synchronized. This property is always set to true. |
| [this[int]](TypeCache.MethodCollection.Index_operator.md) | Gets the element at the specified index. |

### Public Methods

| Method | Description |
| --- | --- |
| [Contains](TypeCache.MethodCollection.Contains.md) | Determines whether an element is in the MethodCollection. |
| [CopyTo](TypeCache.MethodCollection.CopyTo.md) | Copies the collection to an array. |
| [GetEnumerator](TypeCache.MethodCollection.GetEnumerator.md) | Gets an enumerator that iterates through a MethodCollection. |
| [IndexOf](TypeCache.MethodCollection.IndexOf.md) | Gets the first occurrence of an item in the MethodCollection. |
