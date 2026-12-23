---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingSettings.html"
source_sha256: ee4943965eb0fcfcb741fa4bc103d3622a71ce79a6e04ebc0a223b2d3edec0c0
---

# LightingSettings

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-LightingSettings.md "Go to LightingSettings Component in the Manual")

## Declaration

```csharp

```

### Description

An object containing settings for precomputing lighting data, that Unity can serialize as a [Lighting Settings Asset](../Manual/class-LightingSettings.md).

When the Unity Editor precomputes lighting data for a Scene that uses the Baked Global Illumination system or the Enlighten Realtime Global Illumination system, it uses settings from a `LightingSettings` object. The same `LightingSettings` object can be assigned to more than one Scene, which makes it possible to share settings across multiple Scenes.  
  
The following example shows how to create a `LightingSettings` object and assign it to the active Scene using the [Lightmapping.lightingSettings](Lightmapping-lightingSettings.md) API:

```csharp
using UnityEngine;
using UnityEditor;

public class CreateLightingSettingsExample
{
    [MenuItem("Example/Create Lighting Settings")]
    static void CreateExampleLightingSettings()
    {
        // Create an instance of LightingSettings
        LightingSettings lightingSettings = new LightingSettings();

        // Configure the LightingSettings object
        lightingSettings.albedoBoost = 8.0f;

        // Assign the LightingSettings object to the active Scene
        Lightmapping.lightingSettings = lightingSettings;
    }
}
```

The following example shows how to create a `LightingSettings` object, and save it to disk as a Lighting Settings Asset using the [AssetDatabase.CreateAsset](AssetDatabase.CreateAsset.md) API.

```csharp
using UnityEngine;
using UnityEditor;

public class CreateLightingSettingsExample
{
    [MenuItem("Example/Create Lighting Settings")]
    static void SaveExampleLightingSettingsToDisk()
    {
        // Create an instance of LightingSettings
        LightingSettings lightingSettings = new LightingSettings();

        // Configure the LightingSettings object
        lightingSettings.albedoBoost = 8.0f;

        // Save it to your Project, using the .lighting extension
        AssetDatabase.CreateAsset(lightingSettings, "Assets/ExampleLightingSettings.lighting");
    }
}
```

Additional resources: [Lighting Settings Asset](../Manual/class-LightingSettings.md).

### Properties

| Property | Description |
| --- | --- |
| [albedoBoost](LightingSettings-albedoBoost.md) | The intensity of surface albedo throughout the Scene when considered in lighting calculations. This value influences the energy of light at each bounce. (Editor only). |
| [ao](LightingSettings-ao.md) | Whether to apply ambient occlusion to lightmaps. (Editor only). |
| [aoExponentDirect](LightingSettings-aoExponentDirect.md) | Determines the degree to which direct lighting is considered when calculating ambient occlusion in lightmaps. (Editor only). |
| [aoExponentIndirect](LightingSettings-aoExponentIndirect.md) | Sets the contrast of ambient occlusion that Unity applies to indirect lighting in lightmaps. (Editor only). |
| [aoMaxDistance](LightingSettings-aoMaxDistance.md) | The distance that a ray travels before Unity considers it to be unoccluded when calculating ambient occlusion in lightmaps. (Editor only). |
| [bakedGI](LightingSettings-bakedGI.md) | Whether to enable the Baked Global Illumination system for this Scene. |
| [blockAlignedPacking](LightingSettings-blockAlignedPacking.md) | Aligns UV charts in the lightmap to 4x4 texel boundaries. |
| [bruteForcePacking](LightingSettings-bruteForcePacking.md) | Whether to exhaustively check every possible lightmap layout when packing lightmaps. |
| [denoiserTypeAO](LightingSettings-denoiserTypeAO.md) | Determines the type of denoising that the Progressive Lightmapper applies to ambient occlusion in lightmaps. (Editor only). |
| [denoiserTypeDirect](LightingSettings-denoiserTypeDirect.md) | Determines the denoiser that the Progressive Lightmapper applies to direct lighting. (Editor only). |
| [denoiserTypeIndirect](LightingSettings-denoiserTypeIndirect.md) | Determines the denoiser that the Progressive Lightmapper applies to indirect lighting. (Editor only). |
| [directionalityMode](LightingSettings-directionalityMode.md) | Determines whether the lightmapper should generate directional or non-directional lightmaps. (Editor only). |
| [directSampleCount](LightingSettings-directSampleCount.md) | Specifies the number of samples the Progressive Lightmapper uses for direct lighting calculations. (Editor only). |
| [environmentImportanceSampling](LightingSettings-environmentImportanceSampling.md) | Determines whether Progressive Lightmappers use importance sampling when they sample environment lighting while baking. |
| [environmentSampleCount](LightingSettings-environmentSampleCount.md) | Specifies the number of samples the Progressive Lightmapper uses when sampling indirect lighting from the skybox. (Editor only). |
| [extractAO](LightingSettings-extractAO.md) | Whether the Progressive Lightmapper extracts Ambient Occlusion to a separate lightmap. (Editor only). |
| [filteringAtrousPositionSigmaAO](LightingSettings-filteringAtrousPositionSigmaAO.md) | Specifies the threshold the Progressive Lightmapper uses to filter direct light stored in the lightmap when using the A-Trous filter. (Editor only). |
| [filteringAtrousPositionSigmaDirect](LightingSettings-filteringAtrousPositionSigmaDirect.md) | Specifies the threshold the Progressive Lightmapper uses to filter the indirect lighting component of the lightmap when using the A-Trous filter. (Editor only). |
| [filteringAtrousPositionSigmaIndirect](LightingSettings-filteringAtrousPositionSigmaIndirect.md) | Specifies the radius the Progressive Lightmapper uses to filter the ambient occlusion component in the lightmap when you use the Gaussian filter. (Editor only). |
| [filteringGaussianRadiusAO](LightingSettings-filteringGaussianRadiusAO.md) | Specifies the radius the Progressive Lightmapper uses to filter the direct lighting component of the lightmap when you use the Gaussian filter. (Editor only). |
| [filteringGaussianRadiusDirect](LightingSettings-filteringGaussianRadiusDirect.md) | Specifies the radius the Progressive Lightmapper uses to filter the indirect lighting component of the lightmap when you use the Gaussian filter. (Editor only). |
| [filteringGaussianRadiusIndirect](LightingSettings-filteringGaussianRadiusIndirect.md) | Specifies the method that the Progressive Lightmapper uses to reduce noise in lightmaps. (Editor only). |
| [filteringMode](LightingSettings-filteringMode.md) | Specifies the filter type that the Progressive Lightmapper uses for ambient occlusion. (Editor only). |
| [filterTypeAO](LightingSettings-filterTypeAO.md) | Specifies the filter kernel that the Progressive Lightmapper uses for ambient occlusion. (Editor only). |
| [filterTypeDirect](LightingSettings-filterTypeDirect.md) | Specifies the filter kernel that the Progressive Lightmapper uses for the direct lighting. (Editor only). |
| [filterTypeIndirect](LightingSettings-filterTypeIndirect.md) | Specifies whether the Editor calculates the final global illumination light bounce at the same resolution as the baked lightmap. |
| [indirectResolution](LightingSettings-indirectResolution.md) | Defines the number of texels that Enlighten Realtime Global Illumination uses per world unit when calculating indirect lighting. (Editor only). |
| [indirectSampleCount](LightingSettings-indirectSampleCount.md) | Specifies the number of samples the Progressive Lightmapper uses for indirect lighting calculations. (Editor only). |
| [indirectScale](LightingSettings-indirectScale.md) | Multiplies the intensity of of indirect lighting in lightmaps. (Editor only). |
| [lightmapCompression](LightingSettings-lightmapCompression.md) | The level of compression the Editor uses for lightmaps. |
| [lightmapMaxSize](LightingSettings-lightmapMaxSize.md) | The maximum size in pixels of an individual lightmap texture. (Editor only). |
| [lightmapPackingMethod](LightingSettings-lightmapPackingMethod.md) | The algorithm used to pack UV charts into lightmaps. |
| [lightmapPackingMode](LightingSettings-lightmapPackingMode.md) | The approach used to pack UV charts into lightmaps. |
| [lightmapPadding](LightingSettings-lightmapPadding.md) | Sets the distance (in texels) between separate UV tiles in lightmaps. (Editor only). |
| [lightmapper](LightingSettings-lightmapper.md) | Determines which backend to use for baking lightmaps in the Baked Global Illumination system. (Editor only). |
| [lightmapResolution](LightingSettings-lightmapResolution.md) | Defines the number of texels to use per world unit when generating lightmaps. |
| [lightProbeSampleCountMultiplier](LightingSettings-lightProbeSampleCountMultiplier.md) | Specifies the number of samples to use for Light Probes relative to the number of samples for lightmap texels. (Editor only). |
| [maxBounces](LightingSettings-maxBounces.md) | Stores the maximum number of bounces the Progressive Lightmapper computes for indirect lighting. (Editor only) |
| [minBounces](LightingSettings-minBounces.md) | Stores the minimum number of bounces the Progressive Lightmapper computes for indirect lighting. (Editor only) |
| [mixedBakeMode](LightingSettings-mixedBakeMode.md) | Sets the MixedLightingMode that Unity uses for all Mixed Lights in the Scene. (Editor only). |
| [packingAttempts](LightingSettings-packingAttempts.md) | The number of packing attempts before determining the most efficient layout. |
| [prioritizeView](LightingSettings-prioritizeView.md) | Whether the Progressive Lightmapper prioritizes baking visible texels within the frustum of the Scene view. (Editor only). |
| [realtimeEnvironmentLighting](LightingSettings-realtimeEnvironmentLighting.md) | Determines the lightmap that Unity stores environment lighting in. |
| [realtimeGI](LightingSettings-realtimeGI.md) | Whether to enable the Enlighten Realtime Global Illumination system for this Scene. |
| [repackUnderutilizedLightmaps](LightingSettings-repackUnderutilizedLightmaps.md) | When enabled, Unity attempts to repack lightmaps that are mostly empty at a lower resolution. |
| [respectSceneVisibilityWhenBakingGI](LightingSettings-respectSceneVisibilityWhenBakingGI.md) | When Unity is precomputing or baking Global Illumination, respect the Scene Visibility setting of a [[GameObject] with a MeshRenderer or Terrain component. |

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
