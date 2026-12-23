---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TypeCache.FieldInfoCollection.CopyTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TypeCache.FieldInfoCollection.CopyTo.html"
source_sha256: 56739c12cc8efb6739c1bcea8742602ee2f8e1a5186cc75415b6475284a709e1
---

# [TypeCache.FieldInfoCollection](TypeCache.FieldInfoCollection.md).CopyTo

## Declaration

```csharp
public void CopyTo(FieldInfo[] array,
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
| array | The one-dimensional destination array that the elements from [FieldInfoCollection](TypeCache.FieldInfoCollection.md) are copied to. |
| arrayIndex | The zero-based index where elements are copied to in the destination array. |

### Description

Copies the collection to an array.

The destination array should contain enough space to fit the collection. The destination array must be of type *FieldInfo[]*.
