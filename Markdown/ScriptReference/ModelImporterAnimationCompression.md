---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterAnimationCompression.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterAnimationCompression.html"
source_sha256: 57ff938610451280a57d17cd6137726469f9a4c7c165c0ec1359de6f69e35e1d
---

# ModelImporterAnimationCompression

enumeration

## Declaration

```csharp

```

### Description

Animation compression options for [ModelImporter](ModelImporter.md).

Compressing animations saves space in the built game, but more compression
introduces more artifacts in the animations.  
  
Additional resources: [ModelImporter.animationCompression](ModelImporter-animationCompression.md).

### Properties

| Property | Description |
| --- | --- |
| [Off](ModelImporterAnimationCompression.Off.md) | No animation compression. |
| [KeyframeReduction](ModelImporterAnimationCompression.KeyframeReduction.md) | Perform keyframe reduction. |
| [KeyframeReductionAndCompression](ModelImporterAnimationCompression.KeyframeReductionAndCompression.md) | Perform keyframe reduction and compression. |
| [Optimal](ModelImporterAnimationCompression.Optimal.md) | Perform keyframe reduction and choose the best animation curve representation at runtime to reduce memory footprint (default). |
