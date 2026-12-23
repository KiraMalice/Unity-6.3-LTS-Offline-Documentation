---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterClipAnimation-maskNeedsUpdating.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterClipAnimation-maskNeedsUpdating.html"
source_sha256: c9f7ae17d19c3a65ca9f8f8cc0d1b4c4e6894a5e7f79f5e243e994f5201a170b
---

# [ModelImporterClipAnimation](ModelImporterClipAnimation.md).maskNeedsUpdating

## Declaration

```csharp
public bool maskNeedsUpdating;
```

### Description

Returns true when the source AvatarMask has changed. This only happens when [ModelImporterClipAnimation.maskType](ModelImporterClipAnimation-maskType.md) is set to [ClipAnimationMaskType.CopyFromOther](ClipAnimationMaskType.CopyFromOther.md)
To force a reload of the mask, simply set [ModelImporterClipAnimation.maskSource](ModelImporterClipAnimation-maskSource.md) to the desired [AvatarMask](AvatarMask.md).
