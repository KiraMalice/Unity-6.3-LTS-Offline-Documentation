---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ForceReserializeAssetsOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ForceReserializeAssetsOptions.html"
source_sha256: ef4ecbb51d21ff4237fbe97ecf36eb8921d3e4a522ba4035278b199c4875e16a
---

# ForceReserializeAssetsOptions

enumeration

## Declaration

```csharp

```

### Description

Options for [AssetDatabase.ForceReserializeAssets](AssetDatabase.ForceReserializeAssets.md).

### Properties

| Property | Description |
| --- | --- |
| [ReserializeAssets](ForceReserializeAssetsOptions.ReserializeAssets.md) | Specifies that AssetDatabase.ForceReserializeAssets should load, upgrade, and save the assets at the paths passed to the function, but not their accompanying .meta files. |
| [ReserializeMetadata](ForceReserializeAssetsOptions.ReserializeMetadata.md) | Specifies that AssetDatabase.ForceReserializeAssets should load, upgrade, and save the .meta files for the assets at the paths passed to the function, but not the assets themselves. |
| [ReserializeAssetsAndMetadata](ForceReserializeAssetsOptions.ReserializeAssetsAndMetadata.md) | Specifies that AssetDatabase.ForceReserializeAssets should load, upgrade, and save both the assets at the paths passed to the function, and also their accompanying .meta files. |
