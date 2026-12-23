---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Reporting.CommonRoles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Reporting.CommonRoles.html"
source_sha256: a22dfc02849fa5da216be0c56911cfcd3cb3e795e3f5fb69b76f677086f3efa3
---

# CommonRoles

class in
UnityEditor.Build.Reporting

## Declaration

```csharp

```

### Description

This class provides constant values for some of the common roles used by files in the build. The role of each file in the build is available in [BuildFile.role](Build.Reporting.BuildFile-role.md).

### Static Properties

| Property | Description |
| --- | --- |
| [appInfo](Build.Reporting.CommonRoles-appInfo.md) | The BuildFile.role value of the file that provides config information used in Low Integrity mode on Windows. |
| [assetBundle](Build.Reporting.CommonRoles-assetBundle.md) | The BuildFile.role value of built AssetBundle files. |
| [assetBundleTextManifest](Build.Reporting.CommonRoles-assetBundleTextManifest.md) | The BuildFile.role value of an AssetBundle manifest file, produced during the build process, that contains information about the bundle and its dependencies. |
| [bootConfig](Build.Reporting.CommonRoles-bootConfig.md) | The BuildFile.role value of the file that contains configuration information for the very early stages of engine startup. |
| [builtInResources](Build.Reporting.CommonRoles-builtInResources.md) | The BuildFile.role value of the file that contains built-in resources for the engine. |
| [builtInShaders](Build.Reporting.CommonRoles-builtInShaders.md) | The BuildFile.role value of the file that contains Unity's built-in shaders, such as the Standard shader. |
| [crashHandler](Build.Reporting.CommonRoles-crashHandler.md) | The BuildFile.role value of the executable that is used to capture crashes from the player. |
| [debugInfo](Build.Reporting.CommonRoles-debugInfo.md) | The BuildFile.role value of files that contain information for debuggers. |
| [dependentManagedLibrary](Build.Reporting.CommonRoles-dependentManagedLibrary.md) | The BuildFile.role value of a managed library that is present in the build due to being a dependency of a CommonRoles.managedLibrary. |
| [engineLibrary](Build.Reporting.CommonRoles-engineLibrary.md) | The BuildFile.role value of the main Unity runtime when it is built as a separate library. |
| [executable](Build.Reporting.CommonRoles-executable.md) | The BuildFile.role value of an executable - the file that will actually be launched on the target device. |
| [globalGameManagers](Build.Reporting.CommonRoles-globalGameManagers.md) | The BuildFile.role value of the file that contains global Project Settings data for the player. |
| [managedEngineApi](Build.Reporting.CommonRoles-managedEngineApi.md) | The BuildFile.role value of files that provide the managed API for Unity. |
| [managedLibrary](Build.Reporting.CommonRoles-managedLibrary.md) | The BuildFile.role value of a managed assembly, containing compiled script code. |
| [manifestAssetBundle](Build.Reporting.CommonRoles-manifestAssetBundle.md) | The BuildFile.role value of a manifest AssetBundle, which is an AssetBundle that contains information about other AssetBundles and their dependencies. |
| [monoConfig](Build.Reporting.CommonRoles-monoConfig.md) | The BuildFile.role value of files that are used as configuration data by the Mono runtime. |
| [monoRuntime](Build.Reporting.CommonRoles-monoRuntime.md) | The BuildFile.role value of files that make up the Mono runtime itself. |
| [resourcesFile](Build.Reporting.CommonRoles-resourcesFile.md) | The BuildFile.role value of the file that contains the contents of the project's "Resources" folder, packed into a single file. |
| [scene](Build.Reporting.CommonRoles-scene.md) | The BuildFile.role value of a file that contains the packed content of a Scene. |
| [sharedAssets](Build.Reporting.CommonRoles-sharedAssets.md) | The BuildFile.role value of a file that contains asset objects which are shared between Scenes. Examples of asset objects are textures, models, and audio. |
| [streamingAsset](Build.Reporting.CommonRoles-streamingAsset.md) | The BuildFile.role value of files that have been copied into the build without modification from the StreamingAssets folder in the project. |
| [streamingResourceFile](Build.Reporting.CommonRoles-streamingResourceFile.md) | The BuildFile.role value of a file that contains streaming resource data. |
