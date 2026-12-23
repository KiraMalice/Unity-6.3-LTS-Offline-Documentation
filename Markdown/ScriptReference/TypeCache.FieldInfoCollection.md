---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TypeCache.FieldInfoCollection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TypeCache.FieldInfoCollection.html"
source_sha256: d22021cd00d5ee0338692440f6605b5e7b88c1c39d70a5289a39893b67a1c5c1
---

# FieldInfoCollection

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Represents a read-only collection of FieldInfo and implements an IList interface.

**Note:** The collection is immutable for the duration of Unity domain lifecycle. All *IList* methods that might alter the collection always throw *NotSupportedException*.

### Properties

| Property | Description |
| --- | --- |
| [Count](TypeCache.FieldInfoCollection.Count.md) | The number of elements in FieldInfoCollection. |
| [IsFixedSize](TypeCache.FieldInfoCollection.IsFixedSize.md) | Whether the FieldInfoCollection is of a fixed size. This property is always set to true. |
| [IsReadOnly](TypeCache.FieldInfoCollection.IsReadOnly.md) | Whether the FieldInfoCollection is read-only. This property is always set to true. |
| [IsSynchronized](TypeCache.FieldInfoCollection.IsSynchronized.md) | Whether the FieldInfoCollection is synchronized. This property is always set to true. |
| [this[int]](TypeCache.FieldInfoCollection.Index_operator.md) | Gets the element at the specified index. |

### Public Methods

| Method | Description |
| --- | --- |
| [Contains](TypeCache.FieldInfoCollection.Contains.md) | Determines whether an element is in the FieldInfoCollection. |
| [CopyTo](TypeCache.FieldInfoCollection.CopyTo.md) | Copies the collection to an array. |
| [GetEnumerator](TypeCache.FieldInfoCollection.GetEnumerator.md) | Gets an enumerator that iterates through a FieldInfoCollection. |
| [IndexOf](TypeCache.FieldInfoCollection.IndexOf.md) | Gets the first occurrence of an item in the FieldInfoCollection. |
