---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetDefaultImporter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetDefaultImporter.html"
source_sha256: 9a0851881eb168326707e579763f5eee5bba9b6a489ba68537669ad05a8e31d0
---

# [AssetDatabase](AssetDatabase.md).GetDefaultImporter

## Declaration

```csharp
public static Type GetDefaultImporter(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Project relative path for the asset. |

### Returns

**Type**
Importer type.

### Description

Returns the Default Importer associated with the asset located at the supplied path. When no Importer override is set, then the default importer is used. Additional resources: [AssetDatabase.GetImporterOverride](AssetDatabase.GetImporterOverride.md), [AssetDatabase.ClearImporterOverride](AssetDatabase.ClearImporterOverride.md).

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
        var path = "Assets/CompanionCube.fbx";
        AssetDatabase.GetDefaultImporter(path);
        // returns ModelImporter.
        AssetDatabase.GetImporterOverride(path);
        // returns null because no Override Importer is set.
        AssetDatabase.GetAvailableImporters(path);
        // returns [CubeImporter].
        AssetDatabase.SetImporterOverride<CubeImporter>(path);
        // sets CubeImporter as Override Importer.
        AssetDatabase.ClearImporterOverride(path);
        // removes the Override Importer.
        AssetDatabase.GetImporterOverride(path);
        // returns null because no Override Importer is set.
    }

    //This is Example Importer for cube
    [ScriptedImporter(1, new []{"cube" }, new[] { "fbx" })]
    public class CubeImporter : ScriptedImporter
    {
        public override void OnImportAsset(AssetImportContext ctx)
        {
            var cube = GameObject.CreatePrimitive(PrimitiveType.Cube);
            cube.transform.position = new Vector3(0, 0, 0);
            // 'cube' is a GameObject and will be automatically converted into a prefab
            ctx.AddObjectToAsset("main obj", cube);
            ctx.SetMainObject(cube);
        }
    }
}
```
