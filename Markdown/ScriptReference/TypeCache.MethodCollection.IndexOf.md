---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TypeCache.MethodCollection.IndexOf.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TypeCache.MethodCollection.IndexOf.html"
source_sha256: 5c5eefd19d8879b951cb07dbb679cc42e568cde534339a4cb9bb1e2fb6eb33cb
---

# [TypeCache.MethodCollection](TypeCache.MethodCollection.md).IndexOf

## Declaration

```csharp
public int IndexOf(Profiling.FrameDataView.MethodInfo item);
```

## Declaration

```csharp
public int IndexOf(object item);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | The object to locate in the collection. |

### Returns

**int**
Returns the zero-based index of the first occurrence of the item. Returns *-1* if the item is not found.

### Description

Gets the first occurrence of an item in the [MethodCollection](TypeCache.MethodCollection.md).
