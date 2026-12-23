---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.UnsafeGenericPool_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.UnsafeGenericPool_1.html"
source_sha256: bffd76052723d8715c33be07366ec65e9586304acfbf8de45e959d1303b682ba
---

# UnsafeGenericPool<T0>

class in
UnityEngine.Pool

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides a static implementation of [ObjectPool<T0>](Pool.ObjectPool_1.md).

This is an alternative to [GenericPool<T0>](Pool.GenericPool_1.md) which has collection checks disabled.
Some objects generate garbage when they are compared during the collection checks. This version does not perform any collection checks so no garbage will be generated. Note this is not thread-safe.

```csharp
using UnityEngine.Pool;

public class UnsafeGenericPoolPoolExample
{
    class MyClass
    {
        public int someValue;
        public string someString;
    }

    void GetPooled()
    {
        // Get an instance
        var instance = UnsafeGenericPool<MyClass>.Get();

        // Return the instance
        UnsafeGenericPool<MyClass>.Release(instance);
    }
}
```

### Static Methods

| Method | Description |
| --- | --- |
| [Get](Pool.UnsafeGenericPool_1.Get.md) | Get an instance from the pool. If the pool is empty then a new instance will be created. |
| [Release](Pool.UnsafeGenericPool_1.Release.md) | Returns the instance back to the pool. |
