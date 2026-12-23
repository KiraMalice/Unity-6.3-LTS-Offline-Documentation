---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GenerateUniqueAssetPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GenerateUniqueAssetPath.html"
source_sha256: ce8279782c23657fcb13939bcaa0de2e2031493beaff574d4897e4763200edaa
---

# [AssetDatabase](AssetDatabase.md).GenerateUniqueAssetPath

## Declaration

```csharp
public static string GenerateUniqueAssetPath(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The path name to create. |

### Description

Creates a new unique path for an asset.

When you call this method, Unity checks to see whether an asset already exists with the matching path and filename you supply. If it doesn't exist, Unity returns the same string you supplied. If an existing asset has the same path and filename, Unity appends the number 1 to the filename and checks again. It continues incrementing this number and checking again until it finds a filename that doesn't exists, and returns the path with that new unique filename.  
  
All paths generated are relative to the project folder, for example: `Assets/Textures/hello.png`.  
  
By default, Unity uses a space to separate the filename from the number it appends. For example, if you supply the path `Assets/Textures/hello.png` and that file already exists, Unity returns `Assets/Textures/hello 1.png`. To change this behavior, disable the Space Before Number in Asset Names setting in the Editor, or set [EditorSettings.assetNamingUsesSpace](EditorSettings-assetNamingUsesSpace.md) to false.

```csharp
using UnityEditor;
using UnityEngine;

public class GenerateUniqueAssetPathExample : MonoBehaviour
{
    [MenuItem("APIExamples/GenerateUniqueAssetPath")]
    static void GenerateUniqueAssetPathForFilesWithSameName()
    {
        for (int i = 0; i < 5; ++i)
        {
            //The file names that this should create are:
            // Assets/Artifacts/material.mat
            // Assets/Artifacts/material 1.mat
            // Assets/Artifacts/material 2.mat
            // Assets/Artifacts/material 3.mat
            // Assets/Artifacts/material 4.mat
            var uniqueFileName = AssetDatabase.GenerateUniqueAssetPath("Assets/Artifacts/material.mat");

            Material material = new Material(Shader.Find("Specular"));
            AssetDatabase.CreateAsset(material, uniqueFileName);
        }
    }
}
```
