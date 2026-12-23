---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundle.LoadFromMemoryAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundle.LoadFromMemoryAsync.html"
source_sha256: 97277c61b86f7ee4bb9267fbedc56cc11a6e1f0a24e33f1f4ef09360cf4082f4
---

# [AssetBundle](AssetBundle.md).LoadFromMemoryAsync

## Declaration

```csharp
public static AssetBundleCreateRequest LoadFromMemoryAsync(byte[] binary);
```

## Declaration

```csharp
public static AssetBundleCreateRequest LoadFromMemoryAsync(byte[] binary,
uint crc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| binary | Array of bytes with the AssetBundle data. |
| crc | An optional CRC-32 checksum of the uncompressed content. If this is non-zero, then the content will be compared against the checksum before loading it, and give an error if it does not match. |

### Returns

**AssetBundleCreateRequest**
Asynchronous load request for an AssetBundle. Use [AssetBundleCreateRequest.assetBundle](AssetBundleCreateRequest-assetBundle.md) property to get an AssetBundle once it is loaded.

### Description

Asynchronously load an AssetBundle from a memory region.

Use this method to load an AssetBundle from an array of bytes asynchronously. This is useful when you have downloaded the data with encryption using UnityWebRequest and have the unencrypted bytes in memory instead of stored in a file.  
  
Compared to [LoadFromMemory](AssetBundle.LoadFromMemory.md), this version will perform AssetBundle decompression on a background thread, and will not create the AssetBundle object immediately.  
  
The content of the provided byte array is copied to create a temporary AssetBundle file in Memory, and that file is then loaded. Depending on the compression of the original AssetBundle, and the setting for [Caching.compressionEnabled](Caching-compressionEnabled.md),
this may also involve converting the content to LZ4 or uncompressed format. See [AssetBundles compression](../Manual/AssetBundles-Cache.md) for more details.  
  
The following example shows how to use this method. Note, for the sake of keeping the example simple it reads the bytes from disk, which means it has no advantage over calling AssetBundle.LoadFromFileAsync directly.

```csharp
using UnityEngine;
using System.Collections;
using System.IO;

public class Example : MonoBehaviour
{
    IEnumerator LoadFromMemoryAsync(string path)
    {
        AssetBundleCreateRequest createRequest = AssetBundle.LoadFromMemoryAsync(File.ReadAllBytes(path));
        yield return createRequest;
        AssetBundle bundle = createRequest.assetBundle;
        var prefab = bundle.LoadAsset<GameObject>("MyObject");
        Instantiate(prefab);

        bundle.Unload(true);
    }
}
```

Additional resources: [AssetBundleCreateRequest](AssetBundleCreateRequest.md), [LoadFromMemory](AssetBundle.LoadFromMemory.md), [LoadFromFileAsync](AssetBundle.LoadFromFileAsync.md).
