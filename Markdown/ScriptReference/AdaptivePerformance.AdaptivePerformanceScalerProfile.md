---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceScalerProfile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceScalerProfile.html"
source_sha256: 67a71b15856a8b446bdcf4176f1e31565acb0d4b459116d084ea56ee5408ce66
---

# AdaptivePerformanceScalerProfile

class in
UnityEngine.AdaptivePerformance

/

Inherits from:[AdaptivePerformance.AdaptivePerformanceScalerSettings](AdaptivePerformance.AdaptivePerformanceScalerSettings.md)

/

Implemented in:[UnityEngine.AdaptivePerformanceModule](UnityEngine.AdaptivePerformanceModule.md)

## Declaration

```csharp

```

### Description

Scaler profiles are used to combine all settings of scalers into one profile to be able to change the settings of each scaler at once.

### Properties

| Property | Description |
| --- | --- |
| [AddedScalers](AdaptivePerformance.AdaptivePerformanceScalerProfile.AddedScalers.md) | List of custom scalers added to the provider settings via the scaler profile UI. |
| [Name](AdaptivePerformance.AdaptivePerformanceScalerProfile.Name.md) | Name of the Scaler Profile. Used to find profiles and switch them during runtime. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [AdaptiveBatching](AdaptivePerformance.AdaptivePerformanceScalerSettings.AdaptiveBatching.md) | A scaler setting used by AdaptivePerformanceIndexer to control if dynamic batching is enabled. |
| [AdaptiveDecals](AdaptivePerformance.AdaptivePerformanceScalerSettings.AdaptiveDecals.md) | A scaler setting used by AdaptivePerformanceIndexer to change decal properties. |
| [AdaptiveFramerate](AdaptivePerformance.AdaptivePerformanceScalerSettings.AdaptiveFramerate.md) | A scaler setting used by AdaptivePerformanceIndexer to adjust the application update rate using Application.targetFrameRate. |
| [AdaptiveLayerCulling](AdaptivePerformance.AdaptivePerformanceScalerSettings.AdaptiveLayerCulling.md) | A scaler setting used by AdaptivePerformanceIndexer to change the layer culling distance. |
| [AdaptiveLOD](AdaptivePerformance.AdaptivePerformanceScalerSettings.AdaptiveLOD.md) | A scaler setting used by AdaptivePerformanceIndexer for adjusting at what distance LODs are switched. |
| [AdaptiveLut](AdaptivePerformance.AdaptivePerformanceScalerSettings.AdaptiveLut.md) | A scaler setting used by AdaptivePerformanceIndexer to adjust the size of the palette used for color grading in URP. |
| [AdaptiveMSAA](AdaptivePerformance.AdaptivePerformanceScalerSettings.AdaptiveMSAA.md) | A scaler setting used by AdaptivePerformanceIndexer to adjust the level of antialiasing. |
| [AdaptivePhysics](AdaptivePerformance.AdaptivePerformanceScalerSettings.AdaptivePhysics.md) | A scaler setting used by AdaptivePerformanceIndexer to change physics properties. |
| [AdaptiveResolution](AdaptivePerformance.AdaptivePerformanceScalerSettings.AdaptiveResolution.md) | A scaler setting used by AdaptivePerformanceIndexer to adjust the resolution of all render targets that allow dynamic resolution. |
| [AdaptiveShadowCascade](AdaptivePerformance.AdaptivePerformanceScalerSettings.AdaptiveShadowCascade.md) | A scaler setting used by AdaptivePerformanceIndexer to adjust the number of shadow cascades to be used. |
| [AdaptiveShadowDistance](AdaptivePerformance.AdaptivePerformanceScalerSettings.AdaptiveShadowDistance.md) | A scaler setting used by AdaptivePerformanceIndexer to change the distance at which shadows are rendered. |
| [AdaptiveShadowmapResolution](AdaptivePerformance.AdaptivePerformanceScalerSettings.AdaptiveShadowmapResolution.md) | A scaler setting used by AdaptivePerformanceIndexer to adjust the resolution of shadow maps. |
| [AdaptiveShadowQuality](AdaptivePerformance.AdaptivePerformanceScalerSettings.AdaptiveShadowQuality.md) | A scaler setting used by AdaptivePerformanceIndexer to adjust the quality of shadows. |
| [AdaptiveSorting](AdaptivePerformance.AdaptivePerformanceScalerSettings.AdaptiveSorting.md) | A scaler setting used by AdaptivePerformanceIndexer to change if objects in the scene are sorted by depth before rendering to reduce overdraw. |
| [AdaptiveTransparency](AdaptivePerformance.AdaptivePerformanceScalerSettings.AdaptiveTransparency.md) | A scaler setting used by AdaptivePerformanceIndexer to disable transparent objects rendering. |
| [AdaptiveViewDistance](AdaptivePerformance.AdaptivePerformanceScalerSettings.AdaptiveViewDistance.md) | A scaler setting used by AdaptivePerformanceIndexer to change the view distance. |
| [DefaultScalerSettings](AdaptivePerformance.AdaptivePerformanceScalerSettings.DefaultScalerSettings.md) | Returns the list of default scaler settings. |

### Public Methods

| Method | Description |
| --- | --- |
| [ApplySettings](AdaptivePerformance.AdaptivePerformanceScalerSettings.ApplySettings.md) | Apply existing external settings to a scaler to override the existing settings. |
