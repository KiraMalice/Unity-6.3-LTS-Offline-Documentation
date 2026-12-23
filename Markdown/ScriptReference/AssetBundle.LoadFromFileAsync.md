---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundle.LoadFromFileAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundle.LoadFromFileAsync.html"
source_sha256: 8f14b10cffa76cf8a2e099b4136c40e69798f2cbf44d639a7c4436eeba0c59f8
---

# [AssetBundle](AssetBundle.md).LoadFromFileAsync

## Declaration

```csharp
public static AssetBundleCreateRequest LoadFromFileAsync(string path);
```

## Declaration

```csharp
public static AssetBundleCreateRequest LoadFromFileAsync(string path,
uint crc);
```

## Declaration

```csharp
public static AssetBundleCreateRequest LoadFromFileAsync(string path,
uint crc,
ulong offset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Path of the file on disk. |
| crc | An optional CRC-32 checksum of the uncompressed content. If this is non-zero, then the content will be compared against the checksum before loading it, and give an error if it does not match. |
| offset | An optional byte offset. This value specifies where to start reading the AssetBundle from. |

### Returns

**AssetBundleCreateRequest**
Asynchronous load request for an AssetBundle. Use [AssetBundleCreateRequest.assetBundle](AssetBundleCreateRequest-assetBundle.md) property to get an AssetBundle once it is loaded.

### Description

Asynchronously loads an AssetBundle from a file on disk.

The function supports bundles of any compression type.
In case of **LZMA** compression, the data will be decompressed to the memory. See [AssetBundles compression](../Manual/AssetBundles-Cache.md) for more details.  
  
This is the fastest way to load an AssetBundle.

```csharp
using UnityEngine;
using System.Collections;
using System.IO;

public class LoadFromFileAsyncExample : MonoBehaviour
{
    IEnumerator Start()
    {
        var bundleLoadRequest = AssetBundle.LoadFromFileAsync(Path.Combine(Application.streamingAssetsPath, "myassetBundle"));
        yield return bundleLoadRequest;

        var myLoadedAssetBundle = bundleLoadRequest.assetBundle;
        if (myLoadedAssetBundle == null)
        {
            Debug.Log("Failed to load AssetBundle!");
            yield break;
        }

        var assetLoadRequest = myLoadedAssetBundle.LoadAssetAsync<GameObject>("MyObject");
        yield return assetLoadRequest;

        GameObject prefab = assetLoadRequest.asset as GameObject;
        Instantiate(prefab);

        myLoadedAssetBundle.Unload(false);
    }
}
```

Additional resources: [AssetBundleCreateRequest](AssetBundleCreateRequest.md), [LoadFromFile](AssetBundle.LoadFromFile.md).
