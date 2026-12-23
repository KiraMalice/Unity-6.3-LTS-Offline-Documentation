---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings.html"
source_sha256: a6a745de119f3c90f29c252b6218fad3470b044a18193a69dadde89e9d27fb97
---

# GraphicsSettings

class in
UnityEngine.Rendering

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Script interface for [Graphics Settings](../Manual/class-GraphicsSettings.md).

### Static Properties

| Property | Description |
| --- | --- |
| [allConfiguredRenderPipelines](Rendering.GraphicsSettings-allConfiguredRenderPipelines.md) | An array containing the RenderPipelineAsset instances that describe the default render pipeline and any quality level overrides. |
| [cameraRelativeLightCulling](Rendering.GraphicsSettings-cameraRelativeLightCulling.md) | Enable or disable using the camera position as the reference point for culling lights. |
| [cameraRelativeShadowCulling](Rendering.GraphicsSettings-cameraRelativeShadowCulling.md) | Enable or disable using the camera position as the reference point for culling shadows. |
| [currentRenderPipeline](Rendering.GraphicsSettings-currentRenderPipeline.md) | The RenderPipelineAsset that defines the active render pipeline for the current quality level. |
| [currentRenderPipelineAssetType](Rendering.GraphicsSettings-currentRenderPipelineAssetType.md) | The type of the currently active RenderPipelineAsset, or null if there's no currently active Asset. |
| [defaultGateFitMode](Rendering.GraphicsSettings-defaultGateFitMode.md) | Stores the default value for the GateFit property of newly created Cameras. |
| [defaultRenderPipeline](Rendering.GraphicsSettings-defaultRenderPipeline.md) | The RenderPipelineAsset that defines the default render pipeline. |
| [disableBuiltinCustomRenderTextureUpdate](Rendering.GraphicsSettings-disableBuiltinCustomRenderTextureUpdate.md) | Disables the built-in update loop for Custom Render Textures, so that you can write your own update loop. |
| [isScriptableRenderPipelineEnabled](Rendering.GraphicsSettings-isScriptableRenderPipelineEnabled.md) | If the value is true, a Scriptable Render Pipeline is active. |
| [lightProbeOutsideHullStrategy](Rendering.GraphicsSettings-lightProbeOutsideHullStrategy.md) | Defines the way Unity chooses a probe to light a Renderer that is lit by Light Probes but positioned outside the bounds of the Light Probe tetrahedral hull. |
| [lightsUseColorTemperature](Rendering.GraphicsSettings-lightsUseColorTemperature.md) | Whether to use a Light's color temperature when calculating the final color of that Light." |
| [lightsUseLinearIntensity](Rendering.GraphicsSettings-lightsUseLinearIntensity.md) | If this is true, Light intensity is multiplied against linear color values. If it is false, gamma color values are used. |
| [logWhenShaderIsCompiled](Rendering.GraphicsSettings-logWhenShaderIsCompiled.md) | If this is true, a log entry is made each time a shader is compiled at application runtime. |
| [realtimeDirectRectangularAreaLights](Rendering.GraphicsSettings-realtimeDirectRectangularAreaLights.md) | Is the current render pipeline capable of rendering direct lighting for rectangular area Lights? |
| [transparencySortAxis](Rendering.GraphicsSettings-transparencySortAxis.md) | An axis that describes the direction along which the distances of objects are measured for the purpose of sorting. |
| [transparencySortMode](Rendering.GraphicsSettings-transparencySortMode.md) | Transparent object sorting mode. |
| [useScriptableRenderPipelineBatching](Rendering.GraphicsSettings-useScriptableRenderPipelineBatching.md) | Enable/Disable SRP batcher (experimental) at runtime. |
| [videoShadersIncludeMode](Rendering.GraphicsSettings-videoShadersIncludeMode.md) | If and when to include video shaders in the build. |

### Static Methods

| Method | Description |
| --- | --- |
| [ForEach](Rendering.GraphicsSettings.ForEach.md) | Executes the given callback for each IRenderPipelineGraphicsSettings. |
| [GetCustomShader](Rendering.GraphicsSettings.GetCustomShader.md) | Get custom shader used instead of a built-in shader. |
| [GetGraphicsSettings](Rendering.GraphicsSettings.GetGraphicsSettings.md) | Provides a reference to the GraphicSettings object. |
| [GetRenderPipelineSettings](Rendering.GraphicsSettings.GetRenderPipelineSettings.md) | Gets the RenderPipelineGlobalSettings asset assigned to the given RenderPipeline asset. |
| [GetSettingsForRenderPipeline](Rendering.GraphicsSettings.GetSettingsForRenderPipeline.md) | Get the registered RenderPipelineGlobalSettings for the given RenderPipeline. |
| [GetShaderMode](Rendering.GraphicsSettings.GetShaderMode.md) | Get built-in shader mode. |
| [HasShaderDefine](Rendering.GraphicsSettings.HasShaderDefine.md) | Returns true if shader define was set when compiling shaders for current GraphicsTier. Graphics Tiers are only available in the Built-in Render Pipeline. |
| [SetCustomShader](Rendering.GraphicsSettings.SetCustomShader.md) | Set custom shader to use instead of a built-in shader. |
| [SetShaderMode](Rendering.GraphicsSettings.SetShaderMode.md) | Set built-in shader mode. |
| [Subscribe](Rendering.GraphicsSettings.Subscribe.md) | Subscribe to changes of properties in the IRenderPipelineGraphicsSettings. |
| [TryGetCurrentRenderPipelineGlobalSettings](Rendering.GraphicsSettings.TryGetCurrentRenderPipelineGlobalSettings.md) | Obtains the current active pipeline RenderPipelineGlobalSettings. |
| [TryGetRenderPipelineSettings](Rendering.GraphicsSettings.TryGetRenderPipelineSettings.md) | Gets a IRenderPipelineGraphicsSettings from the GraphicsSettings and returns if the setting is found. |
| [TrySetCurrentRenderPipelineGlobalSettings](Rendering.GraphicsSettings.TrySetCurrentRenderPipelineGlobalSettings.md) | Attempts to set the active RenderPipelineGlobalSettings at runtime. |
| [Unsubscribe](Rendering.GraphicsSettings.Unsubscribe.md) | Cancels any subscription to changes of properties of a settings object implemented with the IRenderPipelineGraphicsSettings interface. |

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
