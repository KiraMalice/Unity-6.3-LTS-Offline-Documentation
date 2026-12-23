---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.ObjectPool_1.Clear.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.ObjectPool_1.Clear.html"
source_sha256: dc2c78524d1d0e05a2424d92ff0d6403f494851e4103ecdd25dbca399e3a3a71
---

# [ObjectPool<T0>](Pool.ObjectPool_1.md).Clear

## Declaration

```csharp
public void Clear();
```

### Description

Removes all pooled items and invokes the pool's action on destroy callback for each item in the pool.

The action on destroy callback is the delegate passed to the constructor as the optional `actionOnDestroy` parameter.
