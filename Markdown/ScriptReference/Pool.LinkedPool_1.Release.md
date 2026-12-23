---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.LinkedPool_1.Release.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.LinkedPool_1.Release.html"
source_sha256: a1a62dd49a00c6d00f635308591d50a3f1e4190e26633bd48cab55be479c883e
---

# [LinkedPool<T0>](Pool.LinkedPool_1.md).Release

## Declaration

```csharp
public void Release(T item);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | The instance to return to the pool. |

### Description

Returns the instance back to the pool.

If the pool has collection checks enabled and the instance is already held by the pool then an exception will be thrown.
