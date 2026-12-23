---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildPipeline.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildPipeline.html"
source_sha256: 7b77afbf70889d1382fac2da0ee4e63e22813eb304e07f9584883353964e985e
---

# BuildPipeline

class in
UnityEditor

## Declaration

```csharp

```

### Description

API for building players or AssetBundles.

The BuildPipeline class in the Unity Editor namespace provides essential tools to programmatically [Build Players](BuildPipeline.BuildPlayer.md) and [Build AssetBundles](BuildPipeline.BuildAssetBundles.md).
AssetBundles can be loaded from external sources such as the web, enhancing the flexibility and scalability of content delivery in Unity applications.
The class contains several static properties and methods to facilitate building workflows.  
  
Additional resources: [AssetBundles](../Manual/AssetBundlesIntro.md), [Build Player Pipeline](../Manual/BuildPlayerPipeline.md)

### Static Properties

| Property | Description |
| --- | --- |
| [isBuildingPlayer](BuildPipeline-isBuildingPlayer.md) | Returns true when Unity is actively building a Player or AssetBundles |

### Static Methods

| Method | Description |
| --- | --- |
| [BuildAssetBundles](BuildPipeline.BuildAssetBundles.md) | Builds the AssetBundles in your project. |
| [BuildCanBeAppended](BuildPipeline.BuildCanBeAppended.md) | Checks if Unity can append the build. |
| [BuildPlayer](BuildPipeline.BuildPlayer.md) | Builds a player. |
| [GetBuildTargetName](BuildPipeline.GetBuildTargetName.md) | Given a BuildTarget will return the well known string representation for the build target platform. |
| [GetCRCForAssetBundle](BuildPipeline.GetCRCForAssetBundle.md) | Extract the CRC checksum for the given AssetBundle. |
| [GetHashForAssetBundle](BuildPipeline.GetHashForAssetBundle.md) | Extract the hash for the given AssetBundle. |
| [GetPlaybackEngineDirectory](BuildPipeline.GetPlaybackEngineDirectory.md) | Returns the path of a player directory. For ex., Editor\Data\PlaybackEngines\AndroidPlayer. |
| [GetPlayerConnectionInitiateMode](BuildPipeline.GetPlayerConnectionInitiateMode.md) | Returns the mode currently used by players to initiate a connect to the host. |
| [IsBuildTargetSupported](BuildPipeline.IsBuildTargetSupported.md) | Returns true if the specified build target is currently available in the Editor. |
