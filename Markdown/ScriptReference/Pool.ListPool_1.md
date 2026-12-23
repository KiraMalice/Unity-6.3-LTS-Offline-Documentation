---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.ListPool_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.ListPool_1.html"
source_sha256: bafff76e7601292300d5e1ba959de1315ab8e210d7a620376dd6617e7e5f0460
---

# ListPool<T0>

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

A version of [CollectionPool<T0,T1>](Pool.CollectionPool_2.md) for Lists.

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
        var simplifiedPoints = ListPool<Vector2>.Get();

        // Copy the points into a temp list so we can pass them into the Simplify method
        // When the pooled object leaves the scope it will be Disposed and returned to the pool automatically.
        // This version is ideal for working with temporary lists.
        using (var pooledObject = ListPool<Vector2>.Get(out List<Vector2> tempList))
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

### Inherited Members

### Static Methods

| Method | Description |
| --- | --- |
| [Get](Pool.CollectionPool_2.Get.md) | Get an instance from the pool. If the pool is empty then a new instance will be created. |
| [Release](Pool.CollectionPool_2.Release.md) | Returns the instance back to the pool. |
