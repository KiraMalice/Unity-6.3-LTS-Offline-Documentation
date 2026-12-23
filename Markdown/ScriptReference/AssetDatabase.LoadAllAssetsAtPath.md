---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.LoadAllAssetsAtPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.LoadAllAssetsAtPath.html"
source_sha256: 98d014917b7a6b5b1c293ed9ed37157a78a6b0a7c0a7d58fd05f22b81baba854
---

# [AssetDatabase](AssetDatabase.md).LoadAllAssetsAtPath

## Declaration

```csharp
public static Object[] LoadAllAssetsAtPath(string assetPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPath | Filesystem path to the asset. |

### Returns

**Object[]**
Returns an array of all assets at `assetPath`.

### Description

Obtains an array of all assets at `assetPath`.

Some asset files might contain multiple sub assets (such as a Maya file which may contain multiple Meshes and GameObjects).  
All paths are relative to the project folder, for example: "Assets/MyTextures/hello.png".  
This method returns the [main Asset](AssetDatabase.LoadMainAssetAtPath.md) and all [sub Assets](AssetDatabase.LoadAllAssetRepresentationsAtPath.md) at a given path, including those hidden in the Project view.  
  
**Note**: The main asset is not guaranteed to be at index 0 in the array  
  
Additional resources: [AssetDatabase.LoadMainAssetAtPath](AssetDatabase.LoadMainAssetAtPath.md), [AssetDatabase.LoadAllAssetRepresentationsAtPath](AssetDatabase.LoadAllAssetRepresentationsAtPath.md), [AssetDatabase.AddObjectToAsset](AssetDatabase.AddObjectToAsset.md), [HideFlags.HideInHierarchy](HideFlags.HideInHierarchy.md), [EditorUtility.UnloadUnusedAssetsImmediate](EditorUtility.UnloadUnusedAssetsImmediate.md).

```csharp
using UnityEngine;
using UnityEditor;

public class Example : MonoBehaviour
{
    [MenuItem("AssetDatabase/LoadAllAssetsAtPath")]
    private static void PrintAssets()
    {
        Object[] data = AssetDatabase.LoadAllAssetsAtPath("Assets/MySpriteTexture.png");

        Debug.Log(data.Length + " Assets");

        foreach (Object o in data)
        {
            Debug.Log(o);
        }

        // outputs:
        //  5 Assets
        //  MySpriteTexture (UnityEngine.Texture2D)
        //  MyTexture_0 (UnityEngine.Sprite)
        //  MyTexture_1 (UnityEngine.Sprite)
        //  MyTexture_2 (UnityEngine.Sprite)
        //  MyTexture_3 (UnityEngine.Sprite)
    }
}
```

Additional resources: [AssetDatabase.LoadAssetAtPath](AssetDatabase.LoadAssetAtPath.md).
