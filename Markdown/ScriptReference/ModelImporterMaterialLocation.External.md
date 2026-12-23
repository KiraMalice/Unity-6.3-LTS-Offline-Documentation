---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterMaterialLocation.External.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterMaterialLocation.External.html"
source_sha256: 7e27713587e713c6d1d2f7dac8a9301eec560b8cacd9a482110591669525a803
---

# [ModelImporterMaterialLocation](ModelImporterMaterialLocation.md).External

## Declaration

```csharp

```

### Description

Extract the materials and textures from the model.

Unity extracts the materials to the Materials folder, at the same level as the model file. Unity also extracts the embedded textures to the folder named <modelName>.fbm.  
  
For example, if the model is Assets/Model/MyModel.fbx, then its materials are extracted to Assets/Model/Materials, and the embedded textures are extracted to Assets/Model/MyModel.fbm.  
  
Note: if the Materials folder already contains a material with the same name as a material being extracted, Unity does not replace the existing material.
