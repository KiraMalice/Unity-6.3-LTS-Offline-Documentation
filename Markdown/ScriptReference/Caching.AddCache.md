---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Caching.AddCache.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Caching.AddCache.html"
source_sha256: cfbd3e60fef58386a7dd54d110119552dc1daa2559d678be64f5dd63fe8aa045
---

# [Caching](Caching.md).AddCache

## Declaration

```csharp
public static Cache AddCache(string cachePath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cachePath | Path to the cache folder. |

### Description

Add a cache with the given path.

This allows you to add a new cache to the cache list. A reference to a Cache will be returned.

```csharp
using System.IO;
using UnityEngine;

public class Example : MonoBehaviour
{
    void AddCacheAtPath(string path)
    {
        if (!Directory.Exists(path))
            Directory.CreateDirectory(path);

        Cache newCache = Caching.AddCache(path);

        //Make sure your new Cache is valid
        if (newCache.valid)
        {
            //If you wanted to set your newly created cache to the active cache
            Caching.currentCacheForWriting = newCache;
        }
    }
}
```
