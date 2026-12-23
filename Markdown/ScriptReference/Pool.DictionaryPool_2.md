---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.DictionaryPool_2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.DictionaryPool_2.html"
source_sha256: 218241ea5bd0b50225c110f901d84710baa5ddc473e6a4f295618661cd3b0cef
---

# DictionaryPool<T0,T1>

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

A version of [CollectionPool<T0,T1>](Pool.CollectionPool_2.md) for Dictionaries.

```csharp
using UnityEngine.Pool;

public class Example
{
    void GetPooled()
    {
        // Get a pooled instance
        var instance = DictionaryPool<int, int>.Get();

        // Use the Dictionary

        // Return it back to the pool
        DictionaryPool<int, int>.Release(instance);
    }
}
```

### Inherited Members

### Static Methods

| Method | Description |
| --- | --- |
| [Get](Pool.CollectionPool_2.Get.md) | Get an instance from the pool. If the pool is empty then a new instance will be created. |
| [Release](Pool.CollectionPool_2.Release.md) | Returns the instance back to the pool. |
