---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TypeCache.TypeCollection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TypeCache.TypeCollection.html"
source_sha256: 08752678aa101e776443b35382d9277470e68efe79c25080cfac998dc7c12e18
---

# TypeCollection

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Represents a read-only collection of Type and implements an IList interface.

**Note:** All *IList* methods which might alter the collection always throw *NotSupportedException*.

### Properties

| Property | Description |
| --- | --- |
| [Count](TypeCache.TypeCollection.Count.md) | The number of elements in TypeCollection. |
| [IsFixedSize](TypeCache.TypeCollection.IsFixedSize.md) | Whether the TypeCollection is of a fixed size. This property is always set to true. |
| [IsReadOnly](TypeCache.TypeCollection.IsReadOnly.md) | Whether the TypeCollection is read-only. This property is always set to true. |
| [IsSynchronized](TypeCache.TypeCollection.IsSynchronized.md) | Whether the TypeCollection is synchronized. This property is always set to true. |
| [this[int]](TypeCache.TypeCollection.Index_operator.md) | Gets the element at the specified index. |

### Public Methods

| Method | Description |
| --- | --- |
| [Contains](TypeCache.TypeCollection.Contains.md) | Determines whether an element is in the TypeCollection. |
| [CopyTo](TypeCache.TypeCollection.CopyTo.md) | Copies the collection to an array. |
| [GetEnumerator](TypeCache.TypeCollection.GetEnumerator.md) | Gets an enumerator that iterates through the TypeCollection. |
| [IndexOf](TypeCache.TypeCollection.IndexOf.md) | Gets the first occurrence of an item in the TypeCollection. |
