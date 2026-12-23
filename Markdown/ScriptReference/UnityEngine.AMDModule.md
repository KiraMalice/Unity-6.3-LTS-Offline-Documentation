---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEngine.AMDModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEngine.AMDModule.html"
source_sha256: efdce875565d36753bab95fd253bcf3066b0b6346facb0653689a523db4d9fbf
---

# UnityEngine.AMDModule

## Declaration

```csharp

```

### Description

A module that contains API you can use to interact with AMD graphics cards.

To activate this module at runtime, call AMD.Plugins.LoadPlugin with the AMD.Plugins.Plugin.AMDUnityPlugin value during application startup.

### Classes

| Class | Description |
| --- | --- |
| [AMDUnityPlugin](AMD.AMDUnityPlugin.md) | Provides methods to manage loading and unloading AMD module plugins. |
| [FSR2Context](AMD.FSR2Context.md) | Provides the persistent context for managing FSR2 initialization and per-frame execution state. |
| [GraphicsDevice](AMD.GraphicsDevice.md) | Provides the main entry point for the AMD Module. Use this to interact with the FSR2 feature. |

### Structs

| Struct | Description |
| --- | --- |
| [FSR2CommandExecutionData](AMD.FSR2CommandExecutionData.md) | Represents the state of an FSR2Context. If you call Device.ExecuteFSR2, Unity sends the values in this struct to the runtime. After this, you can change the values in this struct without any side effects. |
| [FSR2CommandInitializationData](AMD.FSR2CommandInitializationData.md) | Represents the initialization state of a FSR2Context. You can only use and set this when calling GraphicsDevice.CreateFeature. |
| [FSR2TextureTable](AMD.FSR2TextureTable.md) | The set of texture slots available for the FSR2Context. SA GraphicsDevice.ExecuteFSR2. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [FfxFsr2InitializationFlags](AMD.FfxFsr2InitializationFlags.md) | Options that represent subfeatures of FSR2. |
| [FSR2Quality](AMD.FSR2Quality.md) | Options for FSR2 performance modes. |
