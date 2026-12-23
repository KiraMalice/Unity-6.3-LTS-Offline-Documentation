---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterClipAnimation-maskSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterClipAnimation-maskSource.html"
source_sha256: a6b54238240b7500c630ea9aaea8becd4f0354ccd0e9ed9fccfffb2ff1f3ff93
---

# [ModelImporterClipAnimation](ModelImporterClipAnimation.md).maskSource

## Declaration

```csharp
public AvatarMask maskSource;
```

### Description

The AvatarMask used to mask transforms during the import process.

A mask can be used to discard transform when importing a clip to reduce memory footprint for this clip. A source mask is only needed if [ModelImporterClipAnimation.maskType](ModelImporterClipAnimation-maskType.md) is set to [ClipAnimationMaskType.CopyFromOther](ClipAnimationMaskType.CopyFromOther.md)
Additional resources: [ClipAnimationMaskType](ClipAnimationMaskType.md).
