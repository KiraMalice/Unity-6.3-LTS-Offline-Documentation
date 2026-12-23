---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MobileTextureSubtarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MobileTextureSubtarget.html"
source_sha256: 322005f4f7d2b5dccdd5a4422fad495f65483d5273884c02e42e409f3236fd59
---

# MobileTextureSubtarget

enumeration

## Declaration

```csharp

```

### Description

Compressed texture format for target build platform.

Additional resources: [EditorUserBuildSettings.androidBuildSubtarget](EditorUserBuildSettings-androidBuildSubtarget.md).

### Properties

| Property | Description |
| --- | --- |
| [Generic](MobileTextureSubtarget.Generic.md) | Don't override texture compression. |
| [DXT](MobileTextureSubtarget.DXT.md) | S3 texture compression. Supported on devices with NVidia Tegra, Vivante and Intel GPUs. |
| [ETC](MobileTextureSubtarget.ETC.md) | ETC1 texture compression (or ETC2 for textures with alpha). ETC1 is supported by all devices. ETC2 is available on devices which support OpenGL ES 3.0. |
| [ETC2](MobileTextureSubtarget.ETC2.md) | ETC2 texture compression. Available on devices which support OpenGL ES 3.0. |
| [ASTC](MobileTextureSubtarget.ASTC.md) | ASTC texture compression. |
