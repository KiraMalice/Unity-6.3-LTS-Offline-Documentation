---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterMaterialName.BasedOnTextureName_Or_ModelNameAndMaterialName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterMaterialName.BasedOnTextureName_Or_ModelNameAndMaterialName.html"
source_sha256: 6ef24831b9252678c157940b1ce8db9397444f84dbd3a46bf59b9914ab67ee87
---

**Method group is Obsolete**

# [ModelImporterMaterialName](ModelImporterMaterialName.md).BasedOnTextureName\_Or\_ModelNameAndMaterialName

## Declaration

```csharp
Obsolete
```

### Description

<textureName>.mat or <modelFileName>-<materialName>.mat material name.

Name materials <textureName>.mat (i.e. diffuse texture name of imported material) when searching for existing or creating new materials. If material
doesn't have a texture or texture doesn't exist in Unity project folder in one of Textures folders, then material will be named
<modelFileName>-<materialName>.mat instead. This option has behaviour compatible with Unity 3.4 and earlier versions
(i.e. same behaviour as ModelImporterGenerateMaterials.PerTexture).
Additional resources: [ModelImporter.materialName](ModelImporter-materialName.md).
