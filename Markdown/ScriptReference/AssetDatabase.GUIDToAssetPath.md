---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GUIDToAssetPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GUIDToAssetPath.html"
source_sha256: e5e73cb7db6f1be46d0df131537467e7d85e1ac349b6d7f9b5dfbaa2b343122b
---

# [AssetDatabase](AssetDatabase.md).GUIDToAssetPath

## Declaration

```csharp
public static string GUIDToAssetPath(string guid);
```

## Declaration

```csharp
public static string GUIDToAssetPath(GUID guid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| guid | The GUID of an asset. |

### Returns

**string**
Path of the asset relative to the project folder.

### Description

Gets the corresponding asset path for the supplied GUID, or an empty string if the GUID can't be found.

Returned paths are relative to the project folder, for example: "Assets/MyTextures/hello.png".

```csharp
using UnityEditor;
using UnityEngine;

public class GUIDToAssetPathExample : MonoBehaviour
{
    [MenuItem("APIExamples/GUIDToAssetPath")]
    static void MaterialPathsInProject()
    {
        var allMaterials = AssetDatabase.FindAssets("t: Material");

        foreach (var guid in allMaterials)
        {
            var path = AssetDatabase.GUIDToAssetPath(guid);
            Debug.Log(path);
        }
    }
}
```

See [AssetDatabase.AssetPathToGUID](AssetDatabase.AssetPathToGUID.md) for a version that returns a string instead of a UnityEditor.GUID.
