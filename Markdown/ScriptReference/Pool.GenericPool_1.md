---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.GenericPool_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.GenericPool_1.html"
source_sha256: c138d9dafe172d61375bf89fa2119049b50f849968c0f7bb9f31a41e294211a5
---

# GenericPool<T0>

class in
UnityEngine.Pool

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides a static implementation of [ObjectPool<T0>](Pool.ObjectPool_1.md).

The GenericPool has collection checks enabled that ensure that when an instance is released it is not already in the pool. Note this is not thread-safe.
Additional resources: [UnsafeGenericPool<T0>](Pool.UnsafeGenericPool_1.md).

```csharp
using UnityEngine.Pool;

public class GenericPoolExample
{
    class MyClass
    {
        public int someValue;
        public string someString;
    }

    void GetPooled()
    {
        // Get an instance
        var instance = GenericPool<MyClass>.Get();

        // Return the instance
        GenericPool<MyClass>.Release(instance);
    }
}
```

### Static Methods

| Method | Description |
| --- | --- |
| [Get](Pool.GenericPool_1.Get.md) | Get an instance from the pool. If the pool is empty then a new instance will be created. |
| [Release](Pool.GenericPool_1.Release.md) | Returns the instance back to the pool. |
