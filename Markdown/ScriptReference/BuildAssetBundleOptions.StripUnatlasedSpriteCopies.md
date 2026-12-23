---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildAssetBundleOptions.StripUnatlasedSpriteCopies.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildAssetBundleOptions.StripUnatlasedSpriteCopies.html"
source_sha256: 7ad2147a7dcd8064e05b3929f834bf0f50aa5ddc6240c56121d5785e7252f975
---

# [BuildAssetBundleOptions](BuildAssetBundleOptions.md).StripUnatlasedSpriteCopies

## Declaration

```csharp

```

### Description

Use to prevent duplicating a texture when it is referenced in multiple bundles. This would primarily happen with particle systems. The new behavior does not duplicate the texture if the sprite does not belong to an atlas. Using this flag is the desired behavior, but is not set by default for backwards compatability reasons.
