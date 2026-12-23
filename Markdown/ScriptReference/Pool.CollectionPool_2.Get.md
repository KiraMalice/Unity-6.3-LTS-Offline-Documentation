---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.CollectionPool_2.Get.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.CollectionPool_2.Get.html"
source_sha256: 975a62d8ca3624e5450a622954138ad457bad34a3c586688aa81264528376485
---

# [CollectionPool<T0,T1>](Pool.CollectionPool_2.md).Get

## Declaration

```csharp
public static TCollection Get();
```

### Returns

**TCollection**
A pooled object or a new instance if the pool is empty.

### Description

Get an instance from the pool. If the pool is empty then a new instance will be created.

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

---

## Declaration

```csharp
public static PooledObject<TCollection> Get(out TCollection value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Out parameter that will contain a reference to an instance from the pool. |

### Returns

**PooledObject<TCollection>**
A PooledObject that will return the instance back to the pool when its Dispose method is called.

### Description

Returns a PooledObject that will automatically return the instance to the pool when it is disposed.
