---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.IsMainAssetAtPathLoaded.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.IsMainAssetAtPathLoaded.html"
source_sha256: 2f2fd636892f3ab7d79a2b96085ea52d06057375c1e98742d1f89235a316b0a2
---

# [AssetDatabase](AssetDatabase.md).IsMainAssetAtPathLoaded

## Declaration

```csharp
public static bool IsMainAssetAtPathLoaded(string assetPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPath | Filesystem path of the asset to load. |

### Returns

**bool**
Returns true if the main asset object at `assetPath` is loaded in memory.

### Description

Checks whether the main asset object at `assetPath` is loaded in memory.

All paths are relative to the Project folder, for example: "Assets/MyTextures/hello.png".  
  
Additional resources: [AssetDatabase.LoadMainAssetAtPath](AssetDatabase.LoadMainAssetAtPath.md), [Resources.UnloadAsset](Resources.UnloadAsset.md), [EditorUtility.UnloadUnusedAssetsImmediate](EditorUtility.UnloadUnusedAssetsImmediate.md).

```csharp
using UnityEditor;
using UnityEngine;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Is Main Asset At Path Loaded")]
    static void IsMainAssetAtPathLoadedExample()
    {
        //Create a material and unload it
        var materialPath = "Assets/Materials/NewMat0.mat";
        var material = new Material(Shader.Find("Standard"));
        AssetDatabase.CreateAsset(material, materialPath);
        Resources.UnloadAsset(material);

        //This will be false
        Debug.Log(AssetDatabase.IsMainAssetAtPathLoaded(materialPath));
        //Load material into memory
        AssetDatabase.LoadAssetAtPath(materialPath, typeof(Object));
        //This will be true
        Debug.Log(AssetDatabase.IsMainAssetAtPathLoaded(materialPath));
    }
}
```
