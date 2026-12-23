---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorSettings.html"
source_sha256: 47f2807b9d2df3ae3eeda7112e00646e16079747806dad170ebf826afbc00fb8
---

# EditorSettings

class in
UnityEditor

/

Inherits from:[Object](Object.md)

## Declaration

```csharp

```

### Description

User settings for Unity Editor.

Use EditorSettings to apply Editor Project Settings to your Unity Project. You can control settings such as version control, streaming settings, and Asset serialization.  
  
Additional resources: [Editor Project Settings](../Manual/class-EditorManager.md)

### Static Properties

| Property | Description |
| --- | --- |
| [assetNamingUsesSpace](EditorSettings-assetNamingUsesSpace.md) | Controls whether to insert a space before a number in duplicated Asset names. |
| [assetPipelineMode](EditorSettings-assetPipelineMode.md) | Select the assetpipeline mode. |
| [asyncShaderCompilation](EditorSettings-asyncShaderCompilation.md) | Enable asynchronous Shader compilation in Game and Scene view. |
| [cacheServerDownloadBatchSize](EditorSettings-cacheServerDownloadBatchSize.md) | Controls the size of the batches used when making cacheserver download requests. |
| [cacheServerEnableAuth](EditorSettings-cacheServerEnableAuth.md) | Toggle whether to enable authentication to cache server. |
| [cacheServerEnableDownload](EditorSettings-cacheServerEnableDownload.md) | Toggle whether to enable downloading from cache server. |
| [cacheServerEnableTls](EditorSettings-cacheServerEnableTls.md) | Toggle whether to enable TLS encryption to cache server. |
| [cacheServerEnableUpload](EditorSettings-cacheServerEnableUpload.md) | Toggle whether to enable uploading from cache server. |
| [cacheServerEndpoint](EditorSettings-cacheServerEndpoint.md) | Cache server endpoint IP address |
| [cacheServerMode](EditorSettings-cacheServerMode.md) | Select cache server mode |
| [cacheServerNamespacePrefix](EditorSettings-cacheServerNamespacePrefix.md) | Sets the namespace prefix to use for the cache server. |
| [cacheServerValidationMode](EditorSettings-cacheServerValidationMode.md) | Select Accelerator server validation mode. |
| [cachingShaderPreprocessor](EditorSettings-cachingShaderPreprocessor.md) | This property is now obsolete. Unity always uses the Caching Shader Preprocessor. |
| [enableTextureStreamingInEditMode](EditorSettings-enableTextureStreamingInEditMode.md) | Enable texture mipmap streaming system when in Edit Mode. |
| [enableTextureStreamingInPlayMode](EditorSettings-enableTextureStreamingInPlayMode.md) | Enable texture mipmap streaming system when in Play Mode. |
| [enterPlayModeOptions](EditorSettings-enterPlayModeOptions.md) | Determines the state of the Enter Play Mode Options in the Unity Editor. |
| [enterPlayModeOptionsEnabled](EditorSettings-enterPlayModeOptionsEnabled.md) | Determines whether the Enter Play Mode Options are enabled in the Unity Editor or not. |
| [forceAssetUnloadAndGCOnSceneLoad](EditorSettings-forceAssetUnloadAndGCOnSceneLoad.md) | Forces a managed heap garbage collection and unloads unused assets after loading a scene in single mode in the Editor or exiting Prefab Mode. Disabling this can improve performance if you do not rely on managed class finalizers being called at that time. |
| [gameObjectNamingDigits](EditorSettings-gameObjectNamingDigits.md) | Indicates the amount of digits to use for the numbers in a duplicated GameoObject's name. |
| [gameObjectNamingScheme](EditorSettings-gameObjectNamingScheme.md) | Indicates which naming scheme to use for duplicated GameObjects. |
| [lineEndingsForNewScripts](EditorSettings-lineEndingsForNewScripts.md) | Determines what line endings to use in a new C# file created in the Editor. |
| [prefabModeAllowAutoSave](EditorSettings-prefabModeAllowAutoSave.md) | Allow Auto Save in Prefab Mode for this project. |
| [prefabRegularEnvironment](EditorSettings-prefabRegularEnvironment.md) | Allows you to specify a Scene to use as the editing environment for Prefabs. |
| [prefabUIEnvironment](EditorSettings-prefabUIEnvironment.md) | Allows you to specify a Scene to use as the editing environment for UI Prefabs. |
| [projectGenerationRootNamespace](EditorSettings-projectGenerationRootNamespace.md) | Controls which root namespace gets written into the c# .csproj projects that Unity generates. |
| [projectGenerationUserExtensions](EditorSettings-projectGenerationUserExtensions.md) | Controls list of extensions of files that will be included in the c# .csproj projects that Unity generates. |
| [referencedClipsExactNaming](EditorSettings-referencedClipsExactNaming.md) | Controls which referenced clips an humanoid rig is able to update when using @convention files. |
| [refreshImportMode](EditorSettings-refreshImportMode.md) | Controls the Editor's use of parallel processes when it imports assets during an asset database refresh, for this project. |
| [serializeInlineMappingsOnOneLine](EditorSettings-serializeInlineMappingsOnOneLine.md) | Forces Unity to write references and similar YAML structures on one line, which reduces version control noise. |
| [shadowmaskStitching](EditorSettings-shadowmaskStitching.md) | Apply seam stitching to Shadowmask Lightmaps. |
| [spritePackerPaddingPower](EditorSettings-spritePackerPaddingPower.md) | Power of 2 value to add a boundary (padding) to Sprites packed to the Atlas (Legacy Sprite Packer). |
| [unityRemoteCompression](EditorSettings-unityRemoteCompression.md) | Gets or sets compression method used for Unity Remote screen stream. |
| [unityRemoteDevice](EditorSettings-unityRemoteDevice.md) | Gets or sets device ID used for Unity Remote feature. |
| [unityRemoteJoystickSource](EditorSettings-unityRemoteJoystickSource.md) | Gets or sets joystick source used in editor when Unity Remote is connected. |
| [unityRemoteResolution](EditorSettings-unityRemoteResolution.md) | Gets or sets resolution used for Unity Remote screen stream. |
| [useLegacyProbeSampleCount](EditorSettings-useLegacyProbeSampleCount.md) | Enable the legacy fixed sample counts for baking Light Probes with Progressive Lightmapper. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
