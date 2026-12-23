---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo.RegisterImporterUndo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo.RegisterImporterUndo.html"
source_sha256: 217136376f5527401ee4f6061a651eeb70123c92058ebb3a07662d7c59e5768e
---

# [Undo](Undo.md).RegisterImporterUndo

## Declaration

```csharp
public static void RegisterImporterUndo(string path,
string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Path of the asset importer to register for Undo. |
| name | The name of the undo operation. |

### Description

Copies the state of the importer for the given asset path.

This method is used to Undo a [AssetDatabase.SetImporterOverride](AssetDatabase.SetImporterOverride.md) operation.

```csharp
using UnityEditor;
using UnityEngine;
using UnityEditor.AssetImporters;
using UnityEditor.Experimental;

[ScriptedImporter(1, null, new[] {"fbx"})]
class MyFBXImporter : ScriptedImporter
{
    public override void OnImportAsset(AssetImportContext ctx)
    {
        var go = new GameObject("root");
        ctx.AddObjectToAsset("root", go);
        ctx.SetMainObject(go);
    }
}

class ChangeImporterOverrideWithUndo
{
    [MenuItem("Assets/Change Importer To MyFBXImporter With Undo")]
    static void ChangeImporterWithUndo()
    {
        var assetPath = AssetDatabase.GetAssetPath(Selection.activeObject);
        Undo.RegisterImporterUndo(assetPath, "Changed Importer");
        AssetDatabase.SetImporterOverride<MyFBXImporter>(assetPath);
    }
}
```
