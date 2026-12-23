---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.NativeArray_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.NativeArray_1.html"
source_sha256: 9c332d9c42b043e6bbf8fc7bfae10fbaab5f2f24026785c7dc5c874ecaf186c5
---

# NativeArray<T0>

struct in
Unity.Collections

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides a buffer of native memory to managed code, making it possible to share data between managed and native code without marshalling costs.

NativeArray is a fixed-size block of unmanaged memory which you can directly access from managed code. You can use NativeArray instances in jobs and Burst-compiled code, with optional safety checks for bounds, access, and dependencies. You explicitly control allocation and disposal via an allocator, and Unity tracks allocations to help detect memory leaks. You can use the [Unity Collections package](https://docs.unity3d.com/Packages/com.unity.collections@latest ) to further extend its functionality.

### Properties

| Property | Description |
| --- | --- |
| [IsCreated](Unity.Collections.NativeArray_1.IsCreated.md) | Indicates that a NativeArray<T0> has an allocated memory buffer. |
| [Length](Unity.Collections.NativeArray_1.Length.md) | Number of elements in a NativeArray<T0>. |
| [this[int]](Unity.Collections.NativeArray_1.Index_operator.md) | Access NativeArray<T0> elements by index. |

### Constructors

| Constructor | Description |
| --- | --- |
| [NativeArray\_1](Unity.Collections.NativeArray_1-ctor.md) | Creates a NativeArray from an array of elements. |

### Public Methods

| Method | Description |
| --- | --- |
| [AsReadOnly](Unity.Collections.NativeArray_1.AsReadOnly.md) | Casts a NativeArray<T0> to read-only array. |
| [AsReadOnlySpan](Unity.Collections.NativeArray_1.AsReadOnlySpan.md) | Exposes NativeArray<T0> data as a System.ReadOnlySpan<T>. |
| [AsSpan](Unity.Collections.NativeArray_1.AsSpan.md) | Exposes NativeArray<T0> data as a System.Span<T>. |
| [CopyFrom](Unity.Collections.NativeArray_1.CopyFrom.md) | Copies all the elements from a NativeArray<T0> or a managed array of the same length. |
| [CopyTo](Unity.Collections.NativeArray_1.CopyTo.md) | Copies all the elements to another NativeArray<T0> or a managed array of the same length. |
| [Dispose](Unity.Collections.NativeArray_1.Dispose.md) | Disposes a NativeArray<T0>. |
| [Equals](Unity.Collections.NativeArray_1.Equals.md) | Compares two NativeArray<T0> instances. |
| [GetEnumerator](Unity.Collections.NativeArray_1.GetEnumerator.md) | Gets an enumerator. |
| [GetHashCode](Unity.Collections.NativeArray_1.GetHashCode.md) | Gets a hash code for the current instance. |
| [GetSubArray](Unity.Collections.NativeArray_1.GetSubArray.md) | Gets a view into an array starting at the specified index. |
| [Reinterpret](Unity.Collections.NativeArray_1.Reinterpret.md) | Reinterpret a NativeArray<T0> with a different data type (type punning). |
| [ReinterpretLoad](Unity.Collections.NativeArray_1.ReinterpretLoad.md) | Reinterpret and load data starting at underlying index as a different type. |
| [ReinterpretStore](Unity.Collections.NativeArray_1.ReinterpretStore.md) | Reinterpret and store data starting at underlying index as a different type. |
| [ToArray](Unity.Collections.NativeArray_1.ToArray.md) | Convert a NativeArray<T0> to an array. |

### Static Methods

| Method | Description |
| --- | --- |
| [Copy](Unity.Collections.NativeArray_1.Copy.md) | Copies a range of elements from a source array to a destination array, starting from the source index and copying them to the destination index. |
