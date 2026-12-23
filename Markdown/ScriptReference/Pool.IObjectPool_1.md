---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.IObjectPool_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.IObjectPool_1.html"
source_sha256: defd6a0939a27741e89bda39d2cb60b61379a0fc88b4a014cb26b41936a1060b
---

# IObjectPool<T0>

interface in
UnityEngine.Pool

## Declaration

```csharp

```

### Description

Interface for ObjectPools.

Additional resources: [ObjectPool<T0>](Pool.ObjectPool_1.md), [LinkedPool<T0>](Pool.LinkedPool_1.md).

### Properties

| Property | Description |
| --- | --- |
| [CountInactive](Pool.IObjectPool_1.CountInactive.md) | The total amount of items currently in the pool. |

### Public Methods

| Method | Description |
| --- | --- |
| [Clear](Pool.IObjectPool_1.Clear.md) | Removes all pooled items. If the pool contains a destroy callback then it will be called for each item that is in the pool. |
| [Get](Pool.IObjectPool_1.Get.md) | Get an instance from the pool. If the pool is empty then a new instance will be created. |
| [Release](Pool.IObjectPool_1.Release.md) | Returns the instance back to the pool. |
