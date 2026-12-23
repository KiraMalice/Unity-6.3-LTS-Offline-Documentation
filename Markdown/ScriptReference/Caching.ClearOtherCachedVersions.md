---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Caching.ClearOtherCachedVersions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Caching.ClearOtherCachedVersions.html"
source_sha256: 79e49fba7b1abc97cb91db611b187fbdb4f69a44709cae85f4160f0d94b8bf2d
---

# [Caching](Caching.md).ClearOtherCachedVersions

## Declaration

```csharp
public static bool ClearOtherCachedVersions(string assetBundleName,
Hash128 hash);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetBundleName | The AssetBundle name. |
| hash | Version needs to be kept. |

### Returns

**bool**
Returns true when cache clearing succeeded.

### Description

Removes all the cached versions of the AssetBundle from the cache, except for the specified version.

Returns false if any cached bundle is in use.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void ClearOtherCachedVersionsExample(AssetBundle bundleToSave, string manifestBundlePath)
    {
        AssetBundle manifestBundle = AssetBundle.LoadFromFile(manifestBundlePath);
        AssetBundleManifest manifest = manifestBundle.LoadAsset<AssetBundleManifest>("AssetBundleManifest");

        //This will clear all the cached version of this asset bundle except for this specific cached version
        bool success = Caching.ClearOtherCachedVersions(bundleToSave.name, manifest.GetAssetBundleHash(bundleToSave.name));

        if (!success)
        {
            Debug.Log("Unable to clear the caches");
        }

        //Unload the AssetBundle
        manifestBundle.Unload(true);
    }
}
```
