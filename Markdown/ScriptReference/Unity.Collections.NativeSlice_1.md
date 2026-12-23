---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.NativeSlice_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.NativeSlice_1.html"
source_sha256: c0b8a28ca06164f921ed09ab282a44afad5fbc14c0f7505e5f1d26d424e84519
---

# NativeSlice<T0>

struct in
Unity.Collections

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides a view on a buffer of native memory most commonly acquired from a [NativeArray<T0>](Unity.Collections.NativeArray_1.md).

A `NativeSlice` includes safety mechanisms for use with the job system. A `NativeSlice` doesn't own any memory allocations and can't be disposed, unlike a `NativeArray` [NativeArray<T0>](Unity.Collections.NativeArray_1.md).
A `NativeSlice` supports a stride value and doesn't necessarily represent a contiguous memory range. The stride value
determines the number of bytes from the first byte of the element to the first byte of the next element. The stride value
must always be a multiple of the size of the type of the slice in bytes. The stride value allows you to skip elements from the underlying buffer.
By default, the stride is set to the size of the type of slice in bytes. This means that the slice represents a contiguous memory range.
If you don't need a stride and are only working with contiguous memory ranges, use [NativeArray<T0>](Unity.Collections.NativeArray_1.md) instead.

### Properties

| Property | Description |
| --- | --- |
| [Length](Unity.Collections.NativeSlice_1.Length.md) | Represents the number of elements in a NativeSlice<T0>. |
| [Stride](Unity.Collections.NativeSlice_1.Stride.md) | Gets the stride value for the NativeSlice<T0> instance. |
| [this[int]](Unity.Collections.NativeSlice_1.Index_operator.md) | Accesses NativeSlice<T0> elements by index. |

### Constructors

| Constructor | Description |
| --- | --- |
| [NativeSlice\_1](Unity.Collections.NativeSlice_1-ctor.md) | Constructs a new NativeSlice from a NativeArray or NativeSlice. |

### Public Methods

| Method | Description |
| --- | --- |
| [CopyFrom](Unity.Collections.NativeSlice_1.CopyFrom.md) | Copies all the elements from a NativeSlice<T0> or managed array of the same length. |
| [CopyTo](Unity.Collections.NativeSlice_1.CopyTo.md) | Copies all the elements of a NativeSlice<T0> to a NativeArray<T0> or managed array of the same length. |
| [GetEnumerator](Unity.Collections.NativeSlice_1.GetEnumerator.md) | Gets an enumerator to iterate through the elements of a NativeSlice<T0>. |
| [SliceConvert](Unity.Collections.NativeSlice_1.SliceConvert.md) | Reinterprets a NativeSlice with a different data type (type punning). |
| [SliceWithStride](Unity.Collections.NativeSlice_1.SliceWithStride.md) | SliceWithStride. |
| [ToArray](Unity.Collections.NativeSlice_1.ToArray.md) | Converts a NativeSlice<T0> to managed array. |

### Operators

| Operator | Description |
| --- | --- |
| [NativeSlice<T>](Unity.Collections.NativeSlice_1-operator_NativeArrayT.md) | Implicit operator to create a NativeSlice<T0> from a NativeArray<T0>. |
