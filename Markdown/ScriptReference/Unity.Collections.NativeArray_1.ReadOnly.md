---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.NativeArray_1.ReadOnly.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.NativeArray_1.ReadOnly.html"
source_sha256: 17aa54ce0333fc292717b6869b9d877a874b5a3d76ae87b96757d90b375a6fb2
---

# ReadOnly

struct in
Unity.Collections

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents a [NativeArray<T0>](Unity.Collections.NativeArray_1.md) interface constrained to read-only operations.

### Properties

| Property | Description |
| --- | --- |
| [IsCreated](Unity.Collections.NativeArray_1.ReadOnly.IsCreated.md) | Indicates that a ReadOnly has an allocated memory buffer. |
| [Length](Unity.Collections.NativeArray_1.ReadOnly.Length.md) | Provides the number of elements in the ReadOnly. |
| [this[int]](Unity.Collections.NativeArray_1.ReadOnly.Index_operator.md) | Provides read-only access to ReadOnly elements by index. |

### Public Methods

| Method | Description |
| --- | --- |
| [AsReadOnlySpan](Unity.Collections.NativeArray_1.ReadOnly.AsReadOnlySpan.md) | Exposes ReadOnly data as a System.ReadOnlySpan<T>. |
| [CopyTo](Unity.Collections.NativeArray_1.ReadOnly.CopyTo.md) | Copies all elements to a ReadOnly or managed array of the same length. |
| [GetEnumerator](Unity.Collections.NativeArray_1.ReadOnly.GetEnumerator.md) | Gets an enumerator. |
| [Reinterpret](Unity.Collections.NativeArray_1.ReadOnly.Reinterpret.md) | Reinterpret a ReadOnly with a different data type (type punning). |
| [ToArray](Unity.Collections.NativeArray_1.ReadOnly.ToArray.md) | Convert the data in a ReadOnly to a managed array. |
| [UnsafeElementAt](Unity.Collections.NativeArray_1.ReadOnly.UnsafeElementAt.md) | Provides read-only access to ReadOnly elements by index. |
