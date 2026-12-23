---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.SetMainObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.SetMainObject.html"
source_sha256: 090dc18a6d61511d89a2d9fdb3f5427ac52cef73205e39ef953039aa58f40735
---

# [AssetDatabase](AssetDatabase.md).SetMainObject

## Declaration

```csharp
public static void SetMainObject(Object mainObject,
string assetPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mainObject | The object to become the main object. |
| assetPath | Path to the asset file. |

### Description

Specifies which object in the asset file should become the main object after the next import.

All other objects in the asset become children of the main object.
NOTE: This function modifies the importer object, not the asset itself. The next import reflects the change in the imported asset.

```csharp
using UnityEditor;
using UnityEngine;

public class Scriptable : ScriptableObject
{
}
public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Set Main Object Example")]
    public static void SetMainObjectExample()
    {
        //Create a Scriptable Object and a Material
        var materialAsset = new Material(Shader.Find("Standard"));
        var scriptableAssetPath = "Assets/ScriptableObjects/NewObject.asset";
        var mainAsset = ScriptableObject.CreateInstance<Scriptable>();
        AssetDatabase.CreateAsset(mainAsset, scriptableAssetPath);

        //Add the Material to the Scriptable Object
        AssetDatabase.AddObjectToAsset(materialAsset, scriptableAssetPath);
        AssetDatabase.SaveAssets();

        //Set the Material to be the main Object and import it
        AssetDatabase.SetMainObject(materialAsset, scriptableAssetPath);
        AssetDatabase.ImportAsset(scriptableAssetPath);
    }
}
```
