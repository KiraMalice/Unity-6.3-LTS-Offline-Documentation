---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.IObjectPool_1.Release.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.IObjectPool_1.Release.html"
source_sha256: 50c3ba46b021fc1ac88fc0d4d8461b00da03b4b1654e0c88b0474efcec187e49
---

# [IObjectPool<T0>](Pool.IObjectPool_1.md).Release

## Declaration

```csharp
public void Release(T element);
```

### Parameters

| Parameter | Description |
| --- | --- |
| element | The instance to return to the pool. |

### Description

Returns the instance back to the pool.

If the pool has collection checks enabled and the instance is already held by the pool then an exception will be thrown.
