---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Caching.GetAllCachePaths.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Caching.GetAllCachePaths.html"
source_sha256: f65668ba506c409189dc0070765b2fccd1f27d44c4823aed4c12e85ff7a04c55
---

# [Caching](Caching.md).GetAllCachePaths

## Declaration

```csharp
public static void GetAllCachePaths(List<string> cachePaths);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cachePaths | List of all the cache paths. |

### Description

Returns all paths of the cache in the cache list.

```csharp
using System.IO;
using System.Collections.Generic;
using UnityEngine;

public class Example : MonoBehaviour
{
    void GetAllCachePathExample()
    {
        Directory.CreateDirectory("Cache1");
        Directory.CreateDirectory("Cache2");
        Directory.CreateDirectory("Cache3");

        Cache c1 = Caching.AddCache("Cache1"); //Placed in cache list at position 1
        Cache c2 = Caching.AddCache("Cache2"); //Placed in cache list at position 2
        Cache c3 = Caching.AddCache("Cache3"); //Placed in cache list at position 3

        List<string> cachePaths = new List<string>();
        Caching.GetAllCachePaths(cachePaths);

        //cachePaths[0] is Cache1
        //cachePaths[1] is Cache2
        //cachePaths[2] is Cache3
    }
}
```
