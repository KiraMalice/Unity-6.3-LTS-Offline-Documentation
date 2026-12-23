---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEngine.NVIDIAModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEngine.NVIDIAModule.html"
source_sha256: 1bbceaa594b55ed12bb4c45729dfdbb8368f4f992c63b8cb24b614f77321f36c
---

# UnityEngine.NVIDIAModule

## Declaration

```csharp

```

### Description

A module that contains API you can use to interact with NVIDIA graphics cards.

To activate this module at runtime, call NVIDIA.Plugins.LoadPlugin with the NVIDIA.Plugins.Plugin.NVUnityPlugin value during application startup. The class NVIDIA.Device contains the APIs to interact with the graphics cards' specific features.

### Classes

| Class | Description |
| --- | --- |
| [DLSSContext](NVIDIA.DLSSContext.md) | Represents the state of DLSS. |
| [GraphicsDevice](NVIDIA.GraphicsDevice.md) | Provides the main entry point for the NVIDIA Module. Use this to interact with specific NVIDIA graphics card features. |
| [GraphicsDeviceDebugView](NVIDIA.GraphicsDeviceDebugView.md) | Represents a memory snapshot of the current feature states. The memory of the arrays/buffers in this struct are tied to the lifetime of the debug view. Additional resources: GraphicsDevice.CreateDebugView, GraphicsDevice.UpdateDebugView and GraphicsDevice.DeleteDebugView. |
| [NVUnityPlugin](NVIDIA.NVUnityPlugin.md) | Provides methods to manage loading and unloading NVIDIA module plugins. |

### Structs

| Struct | Description |
| --- | --- |
| [DLSSCommandExecutionData](NVIDIA.DLSSCommandExecutionData.md) | Represents the state of a DLSSContext. If you call Device.ExecuteDLSS, Unity sends the values in this struct to the runtime. After this, you can change the values in this struct without any side effects. |
| [DLSSCommandInitializationData](NVIDIA.DLSSCommandInitializationData.md) | Represent the initialization state of a DLSSContext. You can only use and set this when calling GraphicsDevice.CreateFeature. |
| [DLSSDebugFeatureInfos](NVIDIA.DLSSDebugFeatureInfos.md) | Represents debug information for a particular DLSSContext. |
| [DLSSTextureTable](NVIDIA.DLSSTextureTable.md) | The set of texture slots available for the DLSSContext. SA GraphicsDevice.ExecuteDLSS |
| [OptimalDLSSSettingsData](NVIDIA.OptimalDLSSSettingsData.md) | Represents the performance settings that DLSS recommends based on the system's graphics card and the size of the input and output color buffers. Additional resources: GraphicsDevice.GetOptimalSettings |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [DLSSFeatureFlags](NVIDIA.DLSSFeatureFlags.md) | Options that represent subfeatures of DLSS. |
| [DLSSPreset](NVIDIA.DLSSPreset.md) | Options for DLSS render presets, specified for each DLSSQuality mode. |
| [DLSSQuality](NVIDIA.DLSSQuality.md) | Options for DLSS performance modes. |
| [GraphicsDeviceFeature](NVIDIA.GraphicsDeviceFeature.md) | Lists every feature ID the GraphicsDevice API supports. For now, this only includes Deep Learning Super Sampling (DLSS). To check if the device supports a feature, call GraphicsDevice.IsFeatureAvailable. |
