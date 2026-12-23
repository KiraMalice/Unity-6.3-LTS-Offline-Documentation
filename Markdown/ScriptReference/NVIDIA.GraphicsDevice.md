---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.GraphicsDevice.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.GraphicsDevice.html"
source_sha256: aa0fe01add90f28dc3c49bf28716222a393165f25db9ffc6d71a199c85ed667e
---

# GraphicsDevice

class in
UnityEngine.NVIDIA

/

Implemented in:[UnityEngine.NVIDIAModule](UnityEngine.NVIDIAModule.md)

## Declaration

```csharp

```

### Description

Provides the main entry point for the NVIDIA Module. Use this to interact with specific NVIDIA graphics card features.

### Static Properties

| Property | Description |
| --- | --- |
| [device](NVIDIA.GraphicsDevice-device.md) | Gets the device created by GraphicsDevice.CreateGraphicsDevice. If the device hasn't been created this property evaluates to null. |
| [version](NVIDIA.GraphicsDevice-version.md) | Gets the version that corresponds to Unity's host plugin that manages the NVIDIA.NVUnityPlugin official library. |

### Public Methods

| Method | Description |
| --- | --- |
| [CreateDebugView](NVIDIA.GraphicsDevice.CreateDebugView.md) | Creates an object containing debug information of the device. |
| [CreateFeature](NVIDIA.GraphicsDevice.CreateFeature.md) | Creates a specific NVIDIA feature. |
| [DeleteDebugView](NVIDIA.GraphicsDevice.DeleteDebugView.md) | Deletes a debug view created with GraphicsDevice.CreateDebugView. |
| [DestroyFeature](NVIDIA.GraphicsDevice.DestroyFeature.md) | Destroys a specific feature created with GraphicsDevice.CreateFeature. |
| [ExecuteDLSS](NVIDIA.GraphicsDevice.ExecuteDLSS.md) | Records the execution of DLSS into a rendering command buffer. This call does not execute the command buffer, it only appends custom commands into it. |
| [GetOptimalSettings](NVIDIA.GraphicsDevice.GetOptimalSettings.md) | Returns a structure containing the optimal settings for a specific target resolution and quality. |
| [IsFeatureAvailable](NVIDIA.GraphicsDevice.IsFeatureAvailable.md) | Checks if the current NVIDIA graphics card supports the feature you specify using the GraphicsDeviceFeature enum. |
| [UpdateDebugView](NVIDIA.GraphicsDevice.UpdateDebugView.md) | Updates a snapshpot of the debug information for the view object passed. |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateGraphicsDevice](NVIDIA.GraphicsDevice.CreateGraphicsDevice.md) | Creates the main API object. Call this method only once in your application. |
| [GetAvailableDLSSPresetsForQuality](NVIDIA.GraphicsDevice.GetAvailableDLSSPresetsForQuality.md) | Gets a bit mask of available presets for the given DLSSQuality. |
| [GetDLSSPresetExplanation](NVIDIA.GraphicsDevice.GetDLSSPresetExplanation.md) | Gets the explanation for the given preset. |
