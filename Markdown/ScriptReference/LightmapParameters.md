---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightmapParameters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightmapParameters.html"
source_sha256: 104a18c2dca89b05351f812e38a199422f5b6daf17793e7b3d39c77f5e78e8e4
---

# LightmapParameters

class in
UnityEditor

/

Inherits from:[Object](Object.md)

[Switch to Manual](../Manual/class-LightmapParameters.md "Go to LightmapParameters Component in the Manual")

## Declaration

```csharp

```

### Description

Configures how Unity bakes lighting and can be assigned to a [LightingSettings](LightingSettings.md) instance or asset.

Note that Unity's built-in Lightmap Parameters Assets are read-only.  
  
Additional resources: [LightmapParameters.SetLightmapParametersForLightingSettings](LightmapParameters.SetLightmapParametersForLightingSettings.md).

### Properties

| Property | Description |
| --- | --- |
| [antiAliasingSamples](LightmapParameters-antiAliasingSamples.md) | The kernel width the lightmapper uses when sampling a lightmap texel. |
| [AOAntiAliasingSamples](LightmapParameters.AOAntiAliasingSamples.md) | The maximum number of times to supersample a texel to reduce aliasing in AO. |
| [AOQuality](LightmapParameters.AOQuality.md) | The number of rays to cast for computing ambient occlusion. |
| [backFaceTolerance](LightmapParameters-backFaceTolerance.md) | The percentage of rays shot from a ray origin that must hit front faces to be considered usable. |
| [bakedLightmapTag](LightmapParameters-bakedLightmapTag.md) | BakedLightmapTag is an integer that affects the assignment to baked lightmaps. Objects with different values for bakedLightmapTag are guaranteed to not be assigned to the same lightmap even if the other baking parameters are the same. |
| [blurRadius](LightmapParameters-blurRadius.md) | The radius (in texels) of the post-processing filter that blurs baked direct lighting. |
| [clusterResolution](LightmapParameters-clusterResolution.md) | Controls the resolution at which Enlighten Realtime Global Illumination stores and can transfer input light. |
| [directLightQuality](LightmapParameters-directLightQuality.md) | The number of rays used for lights with an area. Allows for accurate soft shadowing. |
| [irradianceBudget](LightmapParameters-irradianceBudget.md) | The amount of data used for Enlighten Realtime Global Illumination texels. Specifies how detailed view of the Scene a texel has. Small values mean more averaged out lighting. |
| [irradianceQuality](LightmapParameters-irradianceQuality.md) | The number of rays to cast for computing irradiance form factors. |
| [isTransparent](LightmapParameters-isTransparent.md) | If enabled, the object appears transparent during GlobalIllumination lighting calculations. |
| [limitLightmapCount](LightmapParameters-limitLightmapCount.md) | If enabled, objects sharing the same lightmap parameters will be packed into LightmapParameters.maxLightmapCount lightmaps. |
| [maxLightmapCount](LightmapParameters-maxLightmapCount.md) | The maximum number of lightmaps created for objects sharing the same lightmap parameters. This property is ignored if LightmapParameters.limitLightmapCount is false. |
| [modellingTolerance](LightmapParameters-modellingTolerance.md) | Maximum size of gaps that can be ignored for GI (multiplier on pixel size). |
| [pushoff](LightmapParameters-pushoff.md) | The distance to offset the ray origin from the geometry when performing ray tracing, in modelling units. Unity applies the offset to all baked lighting: direct lighting, indirect lighting, environment lighting and ambient occlusion. |
| [resolution](LightmapParameters-resolution.md) | The texel resolution per meter used for real-time lightmaps. This value is multiplied by LightingSettings.indirectResolution. |
| [stitchEdges](LightmapParameters-stitchEdges.md) | Whether pairs of edges should be stitched together. |
| [systemTag](LightmapParameters-systemTag.md) | System tag is an integer identifier. It lets you force an object into a different Enlighten Realtime Global Illumination system even though all the other parameters are the same. |

### Public Methods

| Method | Description |
| --- | --- |
| [AssignToLightingSettings](LightmapParameters.AssignToLightingSettings.md) | Assignes itself to a LightingSettings instance or asset. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetLightmapParametersForLightingSettings](LightmapParameters.GetLightmapParametersForLightingSettings.md) | Returns the assigned LightmapParameters for the specified LightingSettings. |
| [SetLightmapParametersForLightingSettings](LightmapParameters.SetLightmapParametersForLightingSettings.md) | Sets the LightmapParameters for the specified LightingSettings. |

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
