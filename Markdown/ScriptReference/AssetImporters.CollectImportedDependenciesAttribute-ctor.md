---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.CollectImportedDependenciesAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.CollectImportedDependenciesAttribute-ctor.html"
source_sha256: 9ae9f39212a03933587dd210c346db0512db07694324954261bb9c554208d3dc
---

# CollectImportedDependenciesAttribute Constructor

## Declaration

```csharp
public CollectImportedDependenciesAttribute(Type importerType,
uint version);
```

### Parameters

| Parameter | Description |
| --- | --- |
| importerType | The type of the importer for which the getter is called by the [AssetDatabase](AssetDatabase.md). |
| version | The version of the imported dependencies getter. |

### Description

Use the CollectImportedDependencies attribute to declare getters for imported dependencies.

It is recommended to always increment the version number of the callback whenever the script is changed. This forces assets imported with lower version numbers to be re-imported.  
  
This example shows how you can declare a dependency between two prefabs imported by the [ModelImporter](ModelImporter.md) and use them in an AssetPostprocessor.

```csharp
using UnityEditor;
using UnityEditor.AssetImporters;
using UnityEngine;

public class ProceduralParentPostprocessor : AssetPostprocessor
{
    private const string s_DependentPath = "Assets/ProceduralPrefab.fbx";
    private const string s_DependencyPath = "Assets/DependencyPrefab.fbx";

    [CollectImportedDependencies(typeof(ModelImporter), 1)]
    public static string[] CollectImportedDependenciesForModelImporter(string assetPath)
    {
        if (assetPath.Equals(s_DependentPath))
            return new[] { s_DependencyPath };

        return null;
    }

    void OnPostprocessMeshHierarchy(GameObject root)
    {
        if (root.name == "ProceduralPrefabRoot")
        {
            // Add a new child game object
            var go = AssetDatabase.LoadMainAssetAtPath(s_DependencyPath) as GameObject;
            Object.Instantiate(go, root.transform, true);
        }
    }
}
```

**Note:** The attribute supports only native importer types with [AssetPostprocessor](AssetPostprocessor.md) callbacks: [ModelImporter](ModelImporter.md), [TextureImporter](TextureImporter.md), [AudioImporter](AudioImporter.md), and [SpeedTreeImporter](SpeedTreeImporter.md).
