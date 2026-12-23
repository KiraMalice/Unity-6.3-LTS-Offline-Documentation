---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Caching.ClearCache.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Caching.ClearCache.html"
source_sha256: f38196af7347388981cfcb2b677e39fc4f94278a909a8f9835503cd736aa8dab
---

# [Caching](Caching.md).ClearCache

## Declaration

```csharp
public static bool ClearCache();
```

## Declaration

```csharp
public static bool ClearCache(int expiration);
```

### Parameters

| Parameter | Description |
| --- | --- |
| expiration | The number of seconds that AssetBundles may remain unused in the cache. |

### Returns

**bool**
True when cache clearing succeeded, false if cache was in use.

### Description

Removes all AssetBundle content that has been cached by the current application.

This method is not available to WebPlayer applications that use the shared cache.  
  
Additional resources: [Downloading Asset Bundles](../Manual/UnityWebRequest-DownloadingAssetBundle.md).

```csharp
using System.IO;
using UnityEngine;

public class Example : MonoBehaviour
{
    void ClearCacheExample()
    {
        Directory.CreateDirectory("Cache1");
        Directory.CreateDirectory("Cache2");
        Directory.CreateDirectory("Cache3");

        Caching.AddCache("Cache1"); //Placed in cache list at position 1
        Caching.AddCache("Cache2"); //Placed in cache list at position 2
        Caching.AddCache("Cache3"); //Placed in cache list at position 3

        //Clears all of the caches
        bool success = Caching.ClearCache();

        if (!success)
        {
            Debug.Log("Unable to clear cache");
        }
    }
}
```

Web player is not supported from 5.4.0 and beyond.
