---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.CollectionPool_2.Release.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.CollectionPool_2.Release.html"
source_sha256: 0ac18d4d2d13083978bf08aa1b33cd27eb2abdf7a45f04a37256b40bbf025f12
---

# [CollectionPool<T0,T1>](Pool.CollectionPool_2.md).Release

## Declaration

```csharp
public static void Release(TCollection toRelease);
```

### Parameters

| Parameter | Description |
| --- | --- |
| toRelease | The instance to return to the pool. |

### Description

Returns the instance back to the pool.

If the pool has collection checks enabled and the instance is already held by the pool then an exception will be thrown.
