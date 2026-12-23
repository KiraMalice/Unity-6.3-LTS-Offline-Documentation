---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterSkinWeights.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterSkinWeights.html"
source_sha256: 497b1571b66bc48dcf38a369e0e87888e3c3e79ef4edad49e63dce7c8c20f9c9
---

# ModelImporterSkinWeights

enumeration

## Declaration

```csharp

```

### Description

Skin weights options for [ModelImporter](ModelImporter.md).

In order to import more than 4 skin weights per vertex, set [ModelImporter.skinWeights](ModelImporter-skinWeights.md) to [ModelImporterSkinWeights.Custom](ModelImporterSkinWeights.Custom.md) and set [ModelImporter.maxBonesPerVertex](ModelImporter-maxBonesPerVertex.md) to the required number. You may also limit the number of bones to less than 4, or set a threshold for the weights via [ModelImporter.minBoneWeight](ModelImporter-minBoneWeight.md).  
  
Note that you must set [QualitySettings.skinWeights](QualitySettings-skinWeights.md) to Unlimited in order for additional skin weights to be used.

### Properties

| Property | Description |
| --- | --- |
| [Standard](ModelImporterSkinWeights.Standard.md) | Import the standard number of bones per vertex (currently 4). |
| [Custom](ModelImporterSkinWeights.Custom.md) | Import a custom number of bones per vertex. |
