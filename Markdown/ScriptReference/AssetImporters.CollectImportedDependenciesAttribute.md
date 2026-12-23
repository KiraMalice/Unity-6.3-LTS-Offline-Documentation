---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.CollectImportedDependenciesAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.CollectImportedDependenciesAttribute.html"
source_sha256: 1a9753006ff25844028e1af246264cff8f64952e03cf304e576e3d8752cf898c
---

# CollectImportedDependenciesAttribute

class in
UnityEditor.AssetImporters

## Declaration

```csharp

```

### Description

Use this method attribute to specify which methods declare dependancies on imported assets. The methods are called by [AssetDatabase](AssetDatabase.md) during import.

The AssetDatabase imports the dependencies declared in methods with this attribute before importing the dependent assets. This also re-imports the dependent asset whenever the dependency asset changes. Use this declared dependency to safely load dependancies in [AssetPostprocessor](AssetPostprocessor.md) callbacks.  
  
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

### Properties

| Property | Description |
| --- | --- |
| [importerType](AssetImporters.CollectImportedDependenciesAttribute-importerType.md) | The type of the importer for which the imported dependency getter is declared. |
| [version](AssetImporters.CollectImportedDependenciesAttribute-version.md) | The version of the imported dependency getter. |

### Constructors

| Constructor | Description |
| --- | --- |
| [CollectImportedDependenciesAttribute](AssetImporters.CollectImportedDependenciesAttribute-ctor.md) | Use the CollectImportedDependencies attribute to declare getters for imported dependencies. |
