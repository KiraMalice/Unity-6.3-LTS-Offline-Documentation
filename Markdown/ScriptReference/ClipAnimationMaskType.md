---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ClipAnimationMaskType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ClipAnimationMaskType.html"
source_sha256: d547e9f6a38a23449667cba07caa827e1761864f120a8488357d03c26a47d82b
---

# ClipAnimationMaskType

enumeration

## Declaration

```csharp

```

### Description

AnimationClip mask options for [ModelImporterClipAnimation](ModelImporterClipAnimation.md).

Mask can be used to specify which transforms animation should be imported when generating the clip.
Additional resources: [ModelImporterClipAnimation.maskType](ModelImporterClipAnimation-maskType.md).

### Properties

| Property | Description |
| --- | --- |
| [CreateFromThisModel](ClipAnimationMaskType.CreateFromThisModel.md) | A mask containing all the transform in the file will be created internally. |
| [CopyFromOther](ClipAnimationMaskType.CopyFromOther.md) | Use a mask from your project to specify which transforms animation should be imported. |
| [None](ClipAnimationMaskType.None.md) | No Mask. All the animation will be imported. |
