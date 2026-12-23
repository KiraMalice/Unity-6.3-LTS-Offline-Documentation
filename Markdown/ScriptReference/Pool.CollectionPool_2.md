---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.CollectionPool_2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.CollectionPool_2.html"
source_sha256: 63bc98afbf6e07beb2ac800d8ed166766d05c7e98311e9c06e9cc3e65af62146
---

# CollectionPool<T0,T1>

class in
UnityEngine.Pool

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A Collection such as List, HashSet, Dictionary etc can be pooled and reused by using a CollectionPool.

Note the CollectionPool is not thread-safe. Additional resources: [DictionaryPool<T0,T1>](Pool.DictionaryPool_2.md), [HashSetPool<T0>](Pool.HashSetPool_1.md), [ListPool<T0>](Pool.ListPool_1.md).

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Pool;

// This example shows how both version of Get could be used to simplify a line of points.
public class Simplify2DLine
{
    public List<Vector2> SimplifyLine(Vector2[] points)
    {
        // This version will only be returned to the pool if we call Release on it.
        var simplifiedPoints = CollectionPool<List<Vector2>, Vector2>.Get();

        // Copy the points into a temp list so we can pass them into the Simplify method
        // When the pooled object leaves the scope it will be Disposed and returned to the pool automatically.
        // This version is ideal for working with temporary lists.
        using (CollectionPool<List<Vector2>, Vector2>.Get(out List<Vector2> tempList))
        {
            for (int i = 0; i < points.Length; ++i)
            {
                tempList.Add(points[i]);
            }

            LineUtility.Simplify(tempList, 1.5f, simplifiedPoints);
        }
        return simplifiedPoints;
    }
}
```

### Static Methods

| Method | Description |
| --- | --- |
| [Get](Pool.CollectionPool_2.Get.md) | Get an instance from the pool. If the pool is empty then a new instance will be created. |
| [Release](Pool.CollectionPool_2.Release.md) | Returns the instance back to the pool. |
