---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TypeCache.MethodCollection.CopyTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TypeCache.MethodCollection.CopyTo.html"
source_sha256: 72e7ca1d344f8b34a644ca8648db11f92da0089393569872865d71be1b2986e1
---

# [TypeCache.MethodCollection](TypeCache.MethodCollection.md).CopyTo

## Declaration

```csharp
public void CopyTo(MethodInfo[] array,
int arrayIndex);
```

## Declaration

```csharp
public void CopyTo(Array array,
int arrayIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| array | The one-dimensional destination Array to which elements are copied from [MethodCollection](TypeCache.MethodCollection.md). |
| arrayIndex | The zero-based index where elements are copied to in the destination Array. |

### Description

Copies the collection to an array.

The destination Array should contain enough space to fit the collection. The destination Array must be of type *MethodInfo[]*.
