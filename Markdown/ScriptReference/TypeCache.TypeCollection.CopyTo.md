---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TypeCache.TypeCollection.CopyTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TypeCache.TypeCollection.CopyTo.html"
source_sha256: cea77a3067333a788b9fb86e2b2289eb0ebce1d4038b2e59b0ccf82da05723c9
---

# [TypeCache.TypeCollection](TypeCache.TypeCollection.md).CopyTo

## Declaration

```csharp
public void CopyTo(Type[] array,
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
| array | The one-dimensional destination Array to which elements are copied from [TypeCollection](TypeCache.TypeCollection.md). |
| arrayIndex | The zero-based index where elements are copied to in the destination Array. |

### Description

Copies the collection to an array.

The destination array should contain enough space to fit the collection. The destination array must be of type *Type[]*.
