---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundle.LoadFromFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundle.LoadFromFile.html"
source_sha256: b11c525db82f24e2fcc7c2eb615d5c534cb70ee2e6a1294c5192829e59876978
---

# [AssetBundle](AssetBundle.md).LoadFromFile

## Declaration

```csharp
public static AssetBundle LoadFromFile(string path);
```

## Declaration

```csharp
public static AssetBundle LoadFromFile(string path,
uint crc);
```

## Declaration

```csharp
public static AssetBundle LoadFromFile(string path,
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

**AssetBundle**
Loaded AssetBundle object or null if failed.

### Description

Synchronously loads an AssetBundle from a file on disk.

The function supports bundles of any compression type.
In case of **LZMA** compression, the file content will be fully decompressed into memory and loaded from there. See [AssetBundles compression](../Manual/AssetBundles-Cache.md) for more details.  
  
Compared to [LoadFromFileAsync](AssetBundle.LoadFromFileAsync.md), this version is synchronous and will not return until it is done creating the AssetBundle object.  
  
This is the fastest way to load an AssetBundle.

```csharp
using UnityEngine;
using System.Collections;
using System.IO;

public class LoadFromFileExample : MonoBehaviour
{
    void Start()
    {
        var myLoadedAssetBundle = AssetBundle.LoadFromFile(Path.Combine(Application.streamingAssetsPath, "myassetBundle"));
        if (myLoadedAssetBundle == null)
        {
            Debug.Log("Failed to load AssetBundle!");
            return;
        }

        var prefab = myLoadedAssetBundle.LoadAsset<GameObject>("MyObject");
        Instantiate(prefab);

        myLoadedAssetBundle.Unload(false);
    }
}
```

Additional resources: [AssetBundle](AssetBundle.md), [LoadFromFileAsync](AssetBundle.LoadFromFileAsync.md).
