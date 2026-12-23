---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetAvailableImporters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetAvailableImporters.html"
source_sha256: a1e623c2870f99e81b4b6930e94ddad8d99f558e7b9c2f39886470426e63b370
---

# [AssetDatabase](AssetDatabase.md).GetAvailableImporters

## Declaration

```csharp
public static Type[] GetAvailableImporters(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Project relative path for the asset. |

### Returns

**Type[]**
Returns an array of importer types that can handle the specified Asset.

### Description

Gets the importer types associated with a given Asset path.

```csharp
using System;
using UnityEngine;
using UnityEditor;
using UnityEditor.AssetImporters;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Available Importer Types for cube")]
    static void AvailableImporterTypeCube()
    {
        Type[] CubeTypes = AssetDatabase.GetAvailableImporters("Assets/CompanionCube.cube");
        for (int i = 0; i < CubeTypes.Length; i++)
        {
            Debug.Log("Available Importer Type for cube: " + CubeTypes[i]);
        }
    }

    //This is Example Importer for cube
    [ScriptedImporter(1, "cube")]
    public class CubeImporter : ScriptedImporter
    {
        public override void OnImportAsset(AssetImportContext ctx)
        {
            var cube = GameObject.CreatePrimitive(PrimitiveType.Cube);
            var position = new Vector3(0, 0, 0);
            cube.transform.position = position;
            ctx.AddObjectToAsset("main obj", cube);
            ctx.SetMainObject(cube);
        }
    }
}
```
