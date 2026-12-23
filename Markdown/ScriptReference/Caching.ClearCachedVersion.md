---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Caching.ClearCachedVersion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Caching.ClearCachedVersion.html"
source_sha256: 036a647acb03ff29ca40729eb1915ea2511c07430897e08a884d5edab16a4949
---

# [Caching](Caching.md).ClearCachedVersion

## Declaration

```csharp
public static bool ClearCachedVersion(string assetBundleName,
Hash128 hash);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetBundleName | The AssetBundle name. |
| hash | Version needs to be cleaned. |

### Returns

**bool**
Returns true when cache clearing succeeded. Can return false if any cached bundle is in use.

### Description

Removes the given version of the AssetBundle.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void ClearAssetBundleBundleFromCache(AssetBundle bundleToClear, string manifestBundlePath)
    {
        AssetBundle manifestBundle = AssetBundle.LoadFromFile(manifestBundlePath);
        AssetBundleManifest manifest = manifestBundle.LoadAsset<AssetBundleManifest>("AssetBundleManifest");

        //This will clear the cached version from all caches, not just the currentCacheForWriting
        Caching.ClearCachedVersion(bundleToClear.name, manifest.GetAssetBundleHash(bundleToClear.name));

        //Unload the AssetBundle
        manifestBundle.Unload(true);
    }
}
```
