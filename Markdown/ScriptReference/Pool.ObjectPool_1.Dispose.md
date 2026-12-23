---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.ObjectPool_1.Dispose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.ObjectPool_1.Dispose.html"
source_sha256: ce0db2a0b28ccdf1d8cf2f7c561e52f387c65289016827b0d83e9cabb9972eb8
---

# [ObjectPool<T0>](Pool.ObjectPool_1.md).Dispose

## Declaration

```csharp
public void Dispose();
```

### Description

Removes all pooled items and invokes the pool's action on destroy callback for each item in the pool.

The action on destroy callback is the delegate passed to the constructor as the optional `actionOnDestroy` parameter.
