---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter.SearchAndRemapMaterials.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter.SearchAndRemapMaterials.html"
source_sha256: e093b68d1b77518c76690d9aa9377f82a664255f8f26bccd04f5ea371d35b66d
---

# [ModelImporter](ModelImporter.md).SearchAndRemapMaterials

## Declaration

```csharp
public bool SearchAndRemapMaterials(ModelImporterMaterialName nameOption,
ModelImporterMaterialSearch searchOption);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameOption | The name matching option. |
| searchOption | The search type option. |

### Returns

**bool**
Returns false if the source file is empty or invalid. Returns true otherwise.

### Description

Search the project for matching materials and use them instead of the internal materials.

Unity uses the naming convention specified by nameOption to find and match Material assets in your project and maps them to the model. Use the search option to specify if you want the search to be done project wide, locally or recursive up from the model's location.

```csharp
using UnityEditor;

public class MaterialRemapper : AssetPostprocessor
{
    void OnPreprocessModel()
    {
        ModelImporter modelImporter = assetImporter as ModelImporter;
        modelImporter.SearchAndRemapMaterials(ModelImporterMaterialName.BasedOnMaterialName, ModelImporterMaterialSearch.Everywhere);
    }
}
```
