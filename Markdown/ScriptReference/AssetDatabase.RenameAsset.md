---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.RenameAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.RenameAsset.html"
source_sha256: 7323aef37f6001deb774514b719cc42e12280fb0cac06aad8ffea056d89a4c0d
---

# [AssetDatabase](AssetDatabase.md).RenameAsset

## Declaration

```csharp
public static string RenameAsset(string pathName,
string newName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| pathName | The path where the asset currently resides. |
| newName | The new name which should be given to the asset. |

### Returns

**string**
An empty string, if the asset has been successfully renamed, otherwise an error message.

### Description

Rename an asset file.

All paths are relative to the project folder, for example: "Assets/MyTextures/hello.png".

```csharp
using UnityEngine;
using UnityEditor;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Rename Materials")]
    static void RenameMaterials()
    {
        var matID = 0;
        foreach (var asset in AssetDatabase.FindAssets("t: Material New Material"))
        {
            var path = AssetDatabase.GUIDToAssetPath(asset);
            AssetDatabase.RenameAsset(path, $"ShipMaterial{matID++}");
        }
    }
}
```
