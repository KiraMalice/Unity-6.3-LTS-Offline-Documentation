---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetAssetOrScenePath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetAssetOrScenePath.html"
source_sha256: a98833705dd39b8d5aff517672c01729f670c10d17014c3511ed481546f0394a
---

# [AssetDatabase](AssetDatabase.md).GetAssetOrScenePath

## Declaration

```csharp
public static string GetAssetOrScenePath(Object assetObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetObject | The asset object to check. |

### Description

Returns the path name relative to the project folder where the asset or scene is stored.

All paths are relative to the project folder, for example: "Assets/MyTextures/hello.png"
When a GameObject is part of a scene, the scene path is returned.

```csharp
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Get Asset Or Scene Path Example")]
    static void GetAssetOrScenePathExample()
    {
        var asset = AssetDatabase.LoadAssetAtPath("Assets/Prefabs/Cube123.prefab", typeof(GameObject));
        //This will output Assets/Prefabs/Cube123.prefab
        Debug.Log(AssetDatabase.GetAssetOrScenePath(asset));
        var clone = Instantiate(asset);
        EditorSceneManager.SaveScene(SceneManager.GetActiveScene());
        //This will output Assets/Scenes/SampleScene.unity
        Debug.Log(AssetDatabase.GetAssetOrScenePath(clone));
    }
}
```
