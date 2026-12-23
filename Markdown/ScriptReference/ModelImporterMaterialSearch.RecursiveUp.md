---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterMaterialSearch.RecursiveUp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterMaterialSearch.RecursiveUp.html"
source_sha256: 2d7dd5f806008d1432d0408ff00eea8be4a82801e7b6edeec6a93b4ffd1957cd
---

# [ModelImporterMaterialSearch](ModelImporterMaterialSearch.md).RecursiveUp

## Declaration

```csharp

```

### Description

Recursive-up search in Materials folders.

Unity will perform a recursive-up search for the material in all Materials folders up to the Assets folder.
For example: if model is Assets/Model/MyModel.fbx, then it will try to locate the material in these folders in this order:
Assets/Model/Materials, Assets/Materials.
Additional resources: [ModelImporter.materialSearch](ModelImporter-materialSearch.md).
