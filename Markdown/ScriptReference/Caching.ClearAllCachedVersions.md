---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Caching.ClearAllCachedVersions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Caching.ClearAllCachedVersions.html"
source_sha256: 6576e01228ab8773a10e500db06bb6b0910bd814c51d1f36919e5d957f76c711
---

# [Caching](Caching.md).ClearAllCachedVersions

## Declaration

```csharp
public static bool ClearAllCachedVersions(string assetBundleName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetBundleName | The AssetBundle name. |

### Returns

**bool**
Returns true when cache clearing succeeded.

### Description

Removes all the cached versions of the given AssetBundle from the cache.

Returns false if any cached bundle is in use.

```csharp
using System.Collections;
using UnityEngine.Networking;
using UnityEngine;

public class Example : MonoBehaviour
{
    IEnumerator ClearAllCachedVersionsExample(string uri)
    {
        //Download the bundle
        UnityWebRequest request = UnityWebRequestAssetBundle.GetAssetBundle(uri);
        yield return request.SendWebRequest();
        AssetBundle bundle = DownloadHandlerAssetBundle.GetContent(request);

        //Given the name of an asset bundle, this will clear every cached version across all caches
        Caching.ClearAllCachedVersions(bundle.name);

        //Unload the AssetBundle
        bundle.Unload(true);
    }
}
```
