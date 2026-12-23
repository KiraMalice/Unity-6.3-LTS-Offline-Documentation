---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ContentBuildInterface.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ContentBuildInterface.html"
source_sha256: 0ae31e9c7566e84ca5e2a1cf23f0abc4e3e7031bbb6906d0d1b9b8a1efb67ee9
---

# ContentBuildInterface

class in
UnityEditor.Build.Content

## Declaration

```csharp

```

### Description

Low level interface for building content for Unity.

Note: this class and its members exist to provide low-level support for the **Scriptable Build Pipeline** package. This is intended for internal use only; use the [Scriptable Build Pipeline package](https://docs.unity3d.com/Packages/com.unity.scriptablebuildpipeline@latest/index.html) to implement a fully featured build pipeline. You can install this via the [Unity Package Manager](https://docs.unity3d.com/Packages/com.unity.package-manager-ui@latest/index.html).

### Static Methods

| Method | Description |
| --- | --- |
| [ArchiveAndCompress](Build.Content.ContentBuildInterface.ArchiveAndCompress.md) | Create a Unity archive file, containing the content of one or more resource files. |
| [CalculateBuildUsageTags](Build.Content.ContentBuildInterface.CalculateBuildUsageTags.md) | Calculates the build usage of a set of objects. |
| [CalculatePlayerDependenciesForScene](Build.Content.ContentBuildInterface.CalculatePlayerDependenciesForScene.md) | Calculates the Scene dependency information. |
| [CalculatePlayerSerializationHashForType](Build.Content.ContentBuildInterface.CalculatePlayerSerializationHashForType.md) | Returns a unique hash for a given type's serialized layout. |
| [GenerateAssetBundleBuilds](Build.Content.ContentBuildInterface.GenerateAssetBundleBuilds.md) | Returns an array of AssetBundleBuild structs that detail the current AssetBundle layout, as set through the Inspector and stored in the AssetDatabase. |
| [GetGlobalUsageFromGraphicsSettings](Build.Content.ContentBuildInterface.GetGlobalUsageFromGraphicsSettings.md) | Returns the global usage information calculated by the Shader Stripping section of Graphics Settings. |
| [GetPlayerAssetRepresentations](Build.Content.ContentBuildInterface.GetPlayerAssetRepresentations.md) | Returns a list of visible objects directly contained inside of an asset. |
| [GetPlayerDependenciesForObject](Build.Content.ContentBuildInterface.GetPlayerDependenciesForObject.md) | Returns a list of objects referenced by an object. |
| [GetPlayerDependenciesForObjects](Build.Content.ContentBuildInterface.GetPlayerDependenciesForObjects.md) | Returns a list of objects referenced by a set of objects. |
| [GetPlayerObjectIdentifiersInAsset](Build.Content.ContentBuildInterface.GetPlayerObjectIdentifiersInAsset.md) | Returns a list of objects directly contained inside of an asset. |
| [GetPlayerObjectIdentifiersInSerializedFile](Build.Content.ContentBuildInterface.GetPlayerObjectIdentifiersInSerializedFile.md) | Returns a list of objects directly contained inside of a loose serialized file. |
| [GetTypeForObject](Build.Content.ContentBuildInterface.GetTypeForObject.md) | Returns the System.Type of the ObjectIdentifier specified by objectID. |
| [GetTypeForObjects](Build.Content.ContentBuildInterface.GetTypeForObjects.md) | Returns the System.Type of the ObjectIdentifiers and the referenced SerializeReference class types specified by objectIDs. |
| [GetTypesForObject](Build.Content.ContentBuildInterface.GetTypesForObject.md) | Returns the System.Type of the ObjectIdentifier and the referenced SerializeReference class types specified by objectID. |
| [ObjectIsSupportedInBuild](Build.Content.ContentBuildInterface.ObjectIsSupportedInBuild.md) | Returns True if the passed in target object is a valid runtime object. |
| [StartProfileCapture](Build.Content.ContentBuildInterface.StartProfileCapture.md) | Starts a profile capture to record content build profile events. |
| [StopProfileCapture](Build.Content.ContentBuildInterface.StopProfileCapture.md) | Returns an array of ContentBuildProfileEvent structs that contain information for each occuring event. Also stops the profile capture. |
| [WriteGameManagersSerializedFile](Build.Content.ContentBuildInterface.WriteGameManagersSerializedFile.md) | Writes the current settings of internal Unity game manager classes to the 'globalgamemanagers' file on disk. |
| [WriteSceneSerializedFile](Build.Content.ContentBuildInterface.WriteSceneSerializedFile.md) | Writes Scene objects to a serialized file on disk. |
| [WriteSerializedFile](Build.Content.ContentBuildInterface.WriteSerializedFile.md) | Writes objects to a serialized file on disk. |
