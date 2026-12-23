---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.NativeArray_1.ReadOnly.Reinterpret.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.NativeArray_1.ReadOnly.Reinterpret.html"
source_sha256: 89b6114a0fa13628ad7e391d69d4a91071b3a3f313a1ae5c8b612af314d04e60
---

# [NativeArray<T0>](Unity.Collections.NativeArray_1.ReadOnly.md).Reinterpret

## Declaration

```csharp
public ReadOnly<U> Reinterpret();
```

### Returns

**ReadOnly<U>**
An alias of the [ReadOnly](Unity.Collections.NativeArray_1.ReadOnly.md), but reinterpreted as the target type.

### Description

Reinterpret a [ReadOnly](Unity.Collections.NativeArray_1.ReadOnly.md) with a different data type (type punning).

The sizes of `T` and `U` must match. You can use this method to create a view into memory that has a different element size
and length compared to the source array. For example, an array of float triples can be reinterpreted as an array of 3D vector structs.
