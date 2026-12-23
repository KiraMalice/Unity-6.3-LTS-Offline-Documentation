---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-materialName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-materialName.html"
source_sha256: 23d92d0d3c416131d57d6e04d896749be018fbe7bc3ebeed33af0a06279251b5
---

# [ModelImporter](ModelImporter.md).materialName

## Declaration

```csharp
public ModelImporterMaterialName materialName;
```

### Description

Material naming setting.

When importing new model Unity will generate material name based on this setting and then it will try to locate
existing material with such name, if no such material exists Unity will create a new material by that name.  
  
Additional resources: [ModelImporterMaterialName](ModelImporterMaterialName.md), [materialSearch](ModelImporter-materialSearch.md), [importMaterials](ModelImporter-importMaterials.md).
