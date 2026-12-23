---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineAsset_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineAsset_1.html"
source_sha256: 9d0cc8f0eecf470f459ab798eee0ba7badfaf93aa89fffbbf3761425f73b6280
---

# RenderPipelineAsset<T0>

class in
UnityEngine.Rendering

/

Inherits from:[Rendering.RenderPipelineAsset](Rendering.RenderPipelineAsset.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

An asset that produces a specific IRenderPipeline.

Default implementation of IRenderPipelineAsset. This manages the lifecylces of inherited types, as well as ensures that created IRenderPipeline's are invalidated when the asset is changed.  
  
Additional resources: IRenderPipelineAsset.

### Properties

| Property | Description |
| --- | --- |
| [pipelineType](Rendering.RenderPipelineAsset_1-pipelineType.md) | Returns a RenderPipeline type associated with the given RenderPipelineAsset instance. |
| [renderPipelineShaderTag](Rendering.RenderPipelineAsset_1-renderPipelineShaderTag.md) | Returns the Shader Tag value for the render pipeline that is described by this asset. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |
| [autodeskInteractiveMaskedShader](Rendering.RenderPipelineAsset-autodeskInteractiveMaskedShader.md) | Retrieves the default Autodesk Interactive masked Shader for this pipeline. |
| [autodeskInteractiveShader](Rendering.RenderPipelineAsset-autodeskInteractiveShader.md) | Retrieves the default Autodesk Interactive Shader for this pipeline. |
| [autodeskInteractiveTransparentShader](Rendering.RenderPipelineAsset-autodeskInteractiveTransparentShader.md) | Retrieves the default Autodesk Interactive transparent Shader for this pipeline. |
| [default2DMaskMaterial](Rendering.RenderPipelineAsset-default2DMaskMaterial.md) | Gets the default 2D Mask Material used by Sprite Masks in Universal Render Pipeline. |
| [default2DMaterial](Rendering.RenderPipelineAsset-default2DMaterial.md) | Return the default 2D Material for this pipeline. |
| [defaultLineMaterial](Rendering.RenderPipelineAsset-defaultLineMaterial.md) | Return the default Line Material for this pipeline. |
| [defaultMaterial](Rendering.RenderPipelineAsset-defaultMaterial.md) | Return the default Material for this pipeline. |
| [defaultParticleMaterial](Rendering.RenderPipelineAsset-defaultParticleMaterial.md) | Return the default particle Material for this pipeline. |
| [defaultShader](Rendering.RenderPipelineAsset-defaultShader.md) | Return the default Shader for this pipeline. |
| [defaultSpeedTree7Shader](Rendering.RenderPipelineAsset-defaultSpeedTree7Shader.md) | Return the default SpeedTree v7 Shader for this pipeline. |
| [defaultSpeedTree8Shader](Rendering.RenderPipelineAsset-defaultSpeedTree8Shader.md) | Return the default SpeedTree v8 Shader for this pipeline. |
| [defaultSpeedTree9Shader](Rendering.RenderPipelineAsset-defaultSpeedTree9Shader.md) | Return the default SpeedTree v9 Shader for this pipeline. |
| [defaultTerrainMaterial](Rendering.RenderPipelineAsset-defaultTerrainMaterial.md) | Return the default Terrain Material for this pipeline. |
| [defaultUIETC1SupportedMaterial](Rendering.RenderPipelineAsset-defaultUIETC1SupportedMaterial.md) | Return the default UI ETC1 Material for this pipeline. |
| [defaultUIMaterial](Rendering.RenderPipelineAsset-defaultUIMaterial.md) | Return the default UI Material for this pipeline. |
| [defaultUIOverdrawMaterial](Rendering.RenderPipelineAsset-defaultUIOverdrawMaterial.md) | Return the default UI overdraw Material for this pipeline. |
| [pipelineType](Rendering.RenderPipelineAsset-pipelineType.md) | Returns a RenderPipeline type associated with the given RenderPipelineAsset instance. |
| [renderPipelineShaderTag](Rendering.RenderPipelineAsset-renderPipelineShaderTag.md) | Returns the Shader Tag value for the render pipeline that is described by this asset. |
| [terrainBrushPassIndex](Rendering.RenderPipelineAsset-terrainBrushPassIndex.md) | The render index for the terrain brush in the editor. |
| [terrainDetailGrassBillboardShader](Rendering.RenderPipelineAsset-terrainDetailGrassBillboardShader.md) | Return the detail grass billboard Shader for this pipeline. |
| [terrainDetailGrassShader](Rendering.RenderPipelineAsset-terrainDetailGrassShader.md) | Return the detail grass Shader for this pipeline. |
| [terrainDetailLitShader](Rendering.RenderPipelineAsset-terrainDetailLitShader.md) | Return the detail lit Shader for this pipeline. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Protected Methods

| Method | Description |
| --- | --- |
| [CreatePipeline](Rendering.RenderPipelineAsset.CreatePipeline.md) | Create a IRenderPipeline specific to this asset. |
| [EnsureGlobalSettings](Rendering.RenderPipelineAsset.EnsureGlobalSettings.md) | Ensures Global Settings are ready and registered into GraphicsSettings. |
| [OnDisable](Rendering.RenderPipelineAsset.OnDisable.md) | Default implementation of OnDisable for RenderPipelineAsset. See ScriptableObject.OnDisable |
| [OnValidate](Rendering.RenderPipelineAsset.OnValidate.md) | Default implementation of OnValidate for RenderPipelineAsset. See MonoBehaviour.OnValidate |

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
| [CreateInstance](ScriptableObject.CreateInstance.md) | Creates an instance of a scriptable object. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |

### Messages

| Message | Description |
| --- | --- |
| [Awake](ScriptableObject.Awake.md) | Called when an instance of ScriptableObject is created. |
| [OnDestroy](ScriptableObject.OnDestroy.md) | This function is called when the scriptable object will be destroyed. |
| [OnDisable](ScriptableObject.OnDisable.md) | This function is called when the scriptable object goes out of scope. |
| [OnEnable](ScriptableObject.OnEnable.md) | This function is called when the object is loaded. |
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |
