---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.FileType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.FileType.html"
source_sha256: 9ff7bad4349a5dd7879edccd13dc863dac092d2f70382d445aca09ee625de39f
---

# FileType

enumeration

## Declaration

```csharp

```

### Description

Enum description of the type of file an object comes from.

Note: this enum and its values exist to provide low-level support for the **Scriptable Build Pipeline** package. This is intended for internal use only; use the [Scriptable Build Pipeline package](https://docs.unity3d.com/Packages/com.unity.scriptablebuildpipeline@latest/index.html) to implement a fully featured build pipeline. You can install this via the [Unity Package Manager](https://docs.unity3d.com/Packages/com.unity.package-manager-ui@latest/index.html).

### Properties

| Property | Description |
| --- | --- |
| [NonAssetType](Build.Content.FileType.NonAssetType.md) | Object is contained in file not currently tracked by the AssetDatabase. |
| [DeprecatedCachedAssetType](Build.Content.FileType.DeprecatedCachedAssetType.md) | Object is contained in a very old format. Currently unused. |
| [SerializedAssetType](Build.Content.FileType.SerializedAssetType.md) | Object is contained in a standard asset file type located in the Assets folder. |
| [MetaAssetType](Build.Content.FileType.MetaAssetType.md) | Object is contained in the imported asset meta data located in the Library folder. |
