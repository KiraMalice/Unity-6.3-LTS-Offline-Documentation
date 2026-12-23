---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildPipeline.GetCRCForAssetBundle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildPipeline.GetCRCForAssetBundle.html"
source_sha256: a676ef013f1e8c02e35b69489c801bc4a3a67420449f7f3711235837f3dc61cd
---

# [BuildPipeline](BuildPipeline.md).GetCRCForAssetBundle

## Declaration

```csharp
public static bool GetCRCForAssetBundle(string targetPath,
out uint crc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetPath | Asset bundle path. |
| crc | A resulting checksum of the given asset bundle. |

### Returns

**bool**
True if the method successfully reads the manifest file and extracts the CRC value. False if it cannot find the .manifest file associated to the `targetPath` or fails to parse the CRC value, which might happen due to incorrect paths.

### Description

Extract the CRC checksum for the given AssetBundle.

A 32-bit checksum is generated during the AssetBundle build process and recorded in the .manifest file and exposed by this method.  
  
Additional resources: [CRC Checksums](../Manual/AssetBundles-Integrity.md), [AssetBundleManifest.GetAssetBundleHash](AssetBundleManifest.GetAssetBundleHash.md)

```csharp
using UnityEngine;
using UnityEditor;

public class CheckAssetBundleCRCExample
{
    [MenuItem("Debug/Check AssetBundle CRC")]
    static public void CheckAssetBundleCRC()
    {
        string targetPath = EditorUtility.OpenFilePanel("Pick AssetBundle", "", "");
        uint crc;
        if (targetPath.Length == 0 || !BuildPipeline.GetCRCForAssetBundle(targetPath, out crc))
            return;

        Debug.Log($"AssetBundle {targetPath} has CRC equal to {crc}");
    }
}
```
