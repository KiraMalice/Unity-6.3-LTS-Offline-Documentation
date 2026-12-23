---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.CopyAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.CopyAsset.html"
source_sha256: 1524adcf84b5ed25a84e65ed4d5e136e2c85c676cc07368e3770eef0fb097039
---

# [AssetDatabase](AssetDatabase.md).CopyAsset

## Declaration

```csharp
public static bool CopyAsset(string path,
string newPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Project relative path of the source asset. |
| newPath | Project relative path of the new asset to create. |

### Returns

**bool**
Returns true if the copy operation is successful or false if part of the process fails.

### Description

Duplicates the asset at `path` and stores it at `newPath`.

All paths are relative to the project folder, for example: "Assets/MyTextures/hello.png".

```csharp
using UnityEngine;
using UnityEditor;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Duplicate Material")]
    static void DuplicateMaterial()
    {
        const string assetPath = "Assets/Materials/CarMaterial.mat";
        for (var i = 0; i < 20; i++)
        {
            if(!AssetDatabase.CopyAsset(assetPath, $"Assets/Duplicates/Materials/CarMaterial{i}.mat"))
                Debug.LogWarning($"Failed to copy {assetPath}");
        }
    }
}
```

Any errors and warnings from the copy operation are reported in the log and the console.
