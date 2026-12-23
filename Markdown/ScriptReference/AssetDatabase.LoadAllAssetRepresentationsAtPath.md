---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.LoadAllAssetRepresentationsAtPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.LoadAllAssetRepresentationsAtPath.html"
source_sha256: 9975888f31f85c9f0293c68118cb48ac60f0911d6dee631331eae234e1fab089
---

# [AssetDatabase](AssetDatabase.md).LoadAllAssetRepresentationsAtPath

## Declaration

```csharp
public static Object[] LoadAllAssetRepresentationsAtPath(string assetPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPath | The path of the asset. |

### Returns

**Object[]**
Returns all sub-assets at `assetPath`.

### Description

Obtains all sub-assets at `assetPath`.

This method only returns sub-assets that are visible in the Project view.  
All paths are relative to the project folder, for example: "Assets/MyTextures/hello.png"  
  
**Note**: Sub-assets can be added explicitly via [AssetDatabase.AddObjectToAsset](AssetDatabase.AddObjectToAsset.md)  
Additional resources: [AssetDatabase.LoadMainAssetAtPath](AssetDatabase.LoadMainAssetAtPath.md), [AssetDatabase.LoadAllAssetsAtPath](AssetDatabase.LoadAllAssetsAtPath.md), [HideFlags.HideInHierarchy](HideFlags.HideInHierarchy.md).

```csharp
using UnityEngine;
using UnityEditor;

public class Example : MonoBehaviour
{
    [MenuItem("AssetDatabase/LoadAllAssetRepresentationsAtPath")]
    private static void PrintSubAssets()
    {
        Object[] data = AssetDatabase.LoadAllAssetRepresentationsAtPath("Assets/MySpriteTexture.png");

        Debug.Log(data.Length + " Sub Assets");

        foreach (Object o in data)
        {
            Debug.Log(o);
        }

        // outputs:
        //  4 Sub Assets
        //  MyTexture_0 (UnityEngine.Sprite)
        //  MyTexture_1 (UnityEngine.Sprite)
        //  MyTexture_2 (UnityEngine.Sprite)
        //  MyTexture_3 (UnityEngine.Sprite)
    }
}
```
