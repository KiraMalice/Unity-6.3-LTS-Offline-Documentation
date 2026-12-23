---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.HashSetPool_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.HashSetPool_1.html"
source_sha256: 3f5f276a991141a8ae5bb4d62804e7efbbe12eab91f62e42e57bc851daafed2e
---

# HashSetPool<T0>

class in
UnityEngine.Pool

/

Inherits from:[Pool.CollectionPool\_2](Pool.CollectionPool_2.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A version of [CollectionPool<T0,T1>](Pool.CollectionPool_2.md) for HashSets.

```csharp
using UnityEngine.Pool;

public class Example
{
    void GetPooled()
    {
        // Get a pooled instance
        var instance = HashSetPool<int>.Get();

        // Use the HashSet

        // Return it back to the pool
        HashSetPool<int>.Release(instance);
    }
}
```

### Inherited Members

### Static Methods

| Method | Description |
| --- | --- |
| [Get](Pool.CollectionPool_2.Get.md) | Get an instance from the pool. If the pool is empty then a new instance will be created. |
| [Release](Pool.CollectionPool_2.Release.md) | Returns the instance back to the pool. |
