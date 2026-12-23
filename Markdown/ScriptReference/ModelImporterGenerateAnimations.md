---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterGenerateAnimations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterGenerateAnimations.html"
source_sha256: 57d48f6cfcff6fcbc7e5ed8bcd7cb00567c526f494b037046b36dd78e859aab7
---

# ModelImporterGenerateAnimations

enumeration

## Declaration

```csharp

```

### Description

Animation generation options for [ModelImporter](ModelImporter.md). These options relate to the legacy Animation system, they should only be used when ModelImporter.animationType==ModelImporterAnimationType.Legacy.

Additional resources: [ModelImporter.generateAnimations](ModelImporter-generateAnimations.md).

### Properties

| Property | Description |
| --- | --- |
| [None](ModelImporterGenerateAnimations.None.md) | Do not generate animations. |
| [GenerateAnimations](ModelImporterGenerateAnimations.GenerateAnimations.md) | Default animation import mode (All animations are stored in the root object). |
| [InRoot](ModelImporterGenerateAnimations.InRoot.md) | Generate animations in the transform root objects. |
| [InOriginalRoots](ModelImporterGenerateAnimations.InOriginalRoots.md) | Generate animations in the root objects of the animation package. |
| [InNodes](ModelImporterGenerateAnimations.InNodes.md) | Generate animations in the objects that animate. |
