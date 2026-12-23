---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.NativeArray_1.Reinterpret.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.NativeArray_1.Reinterpret.html"
source_sha256: 17543595c34a60a02e0a87fe0951aef2e9f166919b40aa2b8044d6a8121396d2
---

# [NativeArray<T0>](Unity.Collections.NativeArray_1.md).Reinterpret

## Declaration

```csharp
public NativeArray<U> Reinterpret();
```

## Declaration

```csharp
public NativeArray<U> Reinterpret(int expectedTypeSize);
```

### Parameters

| Parameter | Description |
| --- | --- |
| expectedTypeSize | The expected size (in bytes, as given by sizeof) of the current element type of the array. |

### Returns

**NativeArray<U>**
An alias of the same array, reinterpreted as the target type.

### Description

Reinterpret a [NativeArray<T0>](Unity.Collections.NativeArray_1.md) with a different data type (type punning).

If an expected element size isn't given, the sizes of `T` and `U` must match.  
  
When an expected element size is given, this method allows you to create a view into memory that has a different element size and length compared to the source array. For example, you can reinterpret an array of float triples as an array of 3D vector structs. The expected element size serves as a checkpoint so that the underlying element size in the source array doesn't change size, which would otherwise make all future uses of the reinterpreted array invalid.
