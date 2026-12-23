---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Caching.RemoveCache.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Caching.RemoveCache.html"
source_sha256: 451c09c0fb40e87b38e3344eab8e72d4b4804a3b252faba8407c725207dcd2e5
---

# [Caching](Caching.md).RemoveCache

## Declaration

```csharp
public static bool RemoveCache(Cache cache);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cache | The Cache to be removed. |

### Returns

**bool**
Returns true if the Cache is removed.

### Description

Removes the Cache from cache list.

```csharp
using System.IO;
using UnityEngine;

public class Example : MonoBehaviour
{
    void RemoveCacheExample()
    {
        Directory.CreateDirectory("Cache1");
        Directory.CreateDirectory("Cache2");
        Directory.CreateDirectory("Cache3");

        Cache c1 = Caching.AddCache("Cache1"); //Placed in cache list at position 1
        Cache c2 = Caching.AddCache("Cache2"); //Placed in cache list at position 2
        Cache c3 = Caching.AddCache("Cache3"); //Placed in cache list at position 3

        bool successfullyRemovedCache = Caching.RemoveCache(c1);

        if (!successfullyRemovedCache)
        {
            Debug.Log("Unable to remove cache.");
        }

        //Now, if the remove was successful, the Cache list looks like:
        //Position 0: Default Cache
        //Position 1: Cache2
        //Position 2: Cache3
    }
}
```
