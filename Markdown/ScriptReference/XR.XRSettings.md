---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings.html"
source_sha256: ecb05db90d458812d3c3e7452b0619631e854029bafd0b22327379a24d156122
---

# XRSettings

class in
UnityEngine.XR

/

Implemented in:[UnityEngine.VRModule](UnityEngine.VRModule.md)

## Declaration

```csharp

```

### Description

Global XR related settings.

### Static Properties

| Property | Description |
| --- | --- |
| [appliedRenderViewportScale](XR.XRSettings-appliedRenderViewportScale.md) | Fetches how much of the allocated display texture is applied by the active stereo device at the current frame. |
| [deviceEyeTextureDimension](XR.XRSettings-deviceEyeTextureDimension.md) | Fetch the device eye texture dimension from the active stereo device. |
| [enabled](XR.XRSettings-enabled.md) | Indicates whether Unity loaded and initialized the XR display subsystem. |
| [eyeTextureDesc](XR.XRSettings-eyeTextureDesc.md) | Fetch the eye texture RenderTextureDescriptor from the active stereo device. |
| [eyeTextureHeight](XR.XRSettings-eyeTextureHeight.md) | The current height of an eye texture for the loaded device. |
| [eyeTextureResolutionScale](XR.XRSettings-eyeTextureResolutionScale.md) | Controls the actual size of eye textures as a multiplier of the device's default resolution. |
| [eyeTextureWidth](XR.XRSettings-eyeTextureWidth.md) | The current width of an eye texture for the loaded device. |
| [gameViewRenderMode](XR.XRSettings-gameViewRenderMode.md) | Sets the render mode for the XR device. The render mode controls how the view of the XR device renders in the Game view and in the main window on a host PC. |
| [isDeviceActive](XR.XRSettings-isDeviceActive.md) | Read-only value that can be used to determine if the XR device is active. |
| [loadedDeviceName](XR.XRSettings-loadedDeviceName.md) | Type of XR device that is currently loaded. |
| [occlusionMaskScale](XR.XRSettings-occlusionMaskScale.md) | A scale applied to the standard occulsion mask for each platform. |
| [renderViewportScale](XR.XRSettings-renderViewportScale.md) | Controls how much of the allocated eye texture should be used for rendering. |
| [showDeviceView](XR.XRSettings-showDeviceView.md) | This property has been deprecated. Use XRSettings.gameViewRenderMode instead. |
| [stereoRenderingMode](XR.XRSettings-stereoRenderingMode.md) | The stereo rendering mode that is currently in use. |
| [supportedDevices](XR.XRSettings-supportedDevices.md) | Returns a list of supported XR devices that were included at build time. |
| [useOcclusionMesh](XR.XRSettings-useOcclusionMesh.md) | Specifies whether or not the occlusion mesh should be used when rendering. Enabled by default. |
