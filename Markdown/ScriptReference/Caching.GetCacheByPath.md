---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Caching.GetCacheByPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Caching.GetCacheByPath.html"
source_sha256: 0e06afc8c8ec5c50813374c4dfc0473f91dcc62bc5ce9e2a5554b90bb2069514
---

# [Caching](Caching.md).GetCacheByPath

## Declaration

```csharp
public static Cache GetCacheByPath(string cachePath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cachePath | The cache path. |

### Returns

**Cache**
A reference to the Cache with the given path.

### Description

Returns the Cache that has the given cache path.

```csharp
using System.IO;
using UnityEngine;

public class Example : MonoBehaviour
{
    void GetCacheByPathExample()
    {
        Directory.CreateDirectory("Cache1");
        Directory.CreateDirectory("Cache2");
        Directory.CreateDirectory("Cache3");

        Caching.AddCache("Cache1"); //Placed in cache list at position 1
        Caching.AddCache("Cache2"); //Placed in cache list at position 2
        Caching.AddCache("Cache3"); //Placed in cache list at position 3

        Cache c1 = Caching.GetCacheByPath("Cache1");
        Cache c2 = Caching.GetCacheByPath("Cache2");
        Cache c3 = Caching.GetCacheByPath("Cache3");
    }
}
```
