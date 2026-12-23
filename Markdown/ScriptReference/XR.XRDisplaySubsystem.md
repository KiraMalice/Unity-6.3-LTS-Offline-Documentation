---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.html"
source_sha256: 673c827ca0a9377b72e00e124c20583ff61bbc5540fd3b57b0d0916a0d74b7d6
---

# XRDisplaySubsystem

class in
UnityEngine.XR

/

Inherits from:[IntegratedSubsystem](IntegratedSubsystem.md)

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

An XRDisplaySubsystem controls rendering to a head tracked display.

An XRDisplaySubsystem instance can take up to three frames to fully initialize. You should wait three frames before accessing any of the methods or properties of this class.  
  
The following example uses a coroutine to wait for three frames before it sets the XR display subsystem's foveated rendering properties:

```csharp
using UnityEngine;
using UnityEngine.XR;
using System.Collections;
using System.Collections.Generic;

public class FoveationStarter : MonoBehaviour
{
    List<XRDisplaySubsystem> xrDisplays = new List<XRDisplaySubsystem>();

    void Start()
    {
        StartCoroutine(WaitForXRDisplay());
    }

    IEnumerator WaitForXRDisplay()
    {
        yield return new WaitUntil(() => Time.frameCount >= 3);

        SubsystemManager.GetSubsystems(xrDisplays);
        if (xrDisplays.Count == 1)
        {
            xrDisplays[0].foveatedRenderingLevel = .5f; // half strength
            
            Debug.Log($"Foveated rendering set to {xrDisplays[0].foveatedRenderingLevel}.");
        }
        else
        {
            Debug.LogWarning($"Couldn't find an XRDisplaySubsystem for foveated rendering.");
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [appliedViewportScale](XR.XRDisplaySubsystem-appliedViewportScale.md) | The portion of the allocated display texture used by the active stereo device for the current frame. |
| [contentProtectionEnabled](XR.XRDisplaySubsystem-contentProtectionEnabled.md) | Sets or gets the state of content protection for the current active provider. For most providers, content protection allows you to use write only textures for rendering. This stops the ability for apps to read textures from the graphics card and view/record images that may be protected in some way. |
| [disableLegacyRenderer](XR.XRDisplaySubsystem-disableLegacyRenderer.md) | Disables the legacy renderer while this XRDisplaySubsystem is active. |
| [displayOpaque](XR.XRDisplaySubsystem-displayOpaque.md) | Determines if the current attached device has an opaque display. Most VR devices are opaque in order to increase the immersive experience, AR devices are transparent to allow for interaction with an augmentation of the current environment. |
| [foveatedRenderingFlags](XR.XRDisplaySubsystem-foveatedRenderingFlags.md) | Controls optional behavior of the foveated rendering system. |
| [foveatedRenderingLevel](XR.XRDisplaySubsystem-foveatedRenderingLevel.md) | Controls the intensity of the foveated rendering system. |
| [globalDynamicScale](XR.XRDisplaySubsystem-globalDynamicScale.md) | The current scale factor applied to dynamically scalable eye textures when XR dynamic resolution is active. |
| [hdrOutputSettings](XR.XRDisplaySubsystem-hdrOutputSettings.md) | The HDROutputSettings for the XR Display Subsystem. |
| [occlusionMaskScale](XR.XRDisplaySubsystem-occlusionMaskScale.md) | A scale applied to the standard occulsion mask. |
| [reprojectionMode](XR.XRDisplaySubsystem-reprojectionMode.md) | The kind of reprojection the app requests to stabilize its holographic rendering relative to the user's head motion. |
| [scaleOfAllRenderTargets](XR.XRDisplaySubsystem-scaleOfAllRenderTargets.md) | Controls the size of the textures submitted to the display as a multiplier of the display's default resolution. |
| [scaleOfAllViewports](XR.XRDisplaySubsystem-scaleOfAllViewports.md) | Controls how much of the allocated display texture should be used for rendering. |
| [supportedTextureLayouts](XR.XRDisplaySubsystem-supportedTextureLayouts.md) | Specifies all texture layouts supported by this display subsystem. This var is a bit field that could be combination of XRDisplaySubsystem.TextureLayout. |
| [textureLayout](XR.XRDisplaySubsystem-textureLayout.md) | Set DisplaySubsystem to use certain texture layout. Should query supported texture layout through XRDisplaySubsystem.supportedTextureLayouts first for the capabilities. |
| [zFar](XR.XRDisplaySubsystem-zFar.md) | Set DisplaySubsystem to use zFar for rendering. |
| [zNear](XR.XRDisplaySubsystem-zNear.md) | Set DisplaySubsystem to use zNear for rendering. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddGraphicsThreadMirrorViewBlit](XR.XRDisplaySubsystem.AddGraphicsThreadMirrorViewBlit.md) | This function records the display subsystem's native blit event to the target command buffer. This function is typically called by a scriptable rendering pipeline. |
| [BeginRecordingIfLateLatched](XR.XRDisplaySubsystem.BeginRecordingIfLateLatched.md) | This function enables late latching recording of constant buffer memory locations which are later patched with the latest pose data. |
| [EndRecordingIfLateLatched](XR.XRDisplaySubsystem.EndRecordingIfLateLatched.md) | This function disables late latching recording of constant buffer locations. |
| [GetCullingParameters](XR.XRDisplaySubsystem.GetCullingParameters.md) | Gets culling parameters for a specific culling pass index. |
| [GetMirrorViewBlitDesc](XR.XRDisplaySubsystem.GetMirrorViewBlitDesc.md) | Get a mirror view blit operation descriptor from the current display subsystem. |
| [GetPreferredMirrorBlitMode](XR.XRDisplaySubsystem.GetPreferredMirrorBlitMode.md) | Returns the XR display's preferred mirror blit mode. |
| [GetRenderPass](XR.XRDisplaySubsystem.GetRenderPass.md) | Gets an XRRenderPass of a specific index. |
| [GetRenderPassCount](XR.XRDisplaySubsystem.GetRenderPassCount.md) | The number of XRRenderPass entries for this XR Display. |
| [GetRenderTexture](XR.XRDisplaySubsystem.GetRenderTexture.md) | Given the UnityXRRenderTextureID returned by IUnityXRDisplayInterface::CreateTexture, return the managed UnityEngine.RenderTexture instance. |
| [GetRenderTextureForRenderPass](XR.XRDisplaySubsystem.GetRenderTextureForRenderPass.md) | Given a render pass, return the RenderTexture instance backing that render pass. If the render pass is invalid, or if the render texture does not exist, return null. |
| [GetSharedDepthTextureForRenderPass](XR.XRDisplaySubsystem.GetSharedDepthTextureForRenderPass.md) | Given a render pass, return the shared depth buffer RenderTexture instance backing that render pass. If the render pass is invalid, or if the render texture does not exist, return null. |
| [MarkTransformLateLatched](XR.XRDisplaySubsystem.MarkTransformLateLatched.md) | This marks a given GameObject's transform to be late latched in the next frame. Once marked for late latching, the GameObject transform and its descendants will be updated with the latest VR pose updates before rendering is submitted to the GPU. |
| [ScaledTextureHeight](XR.XRDisplaySubsystem.ScaledTextureHeight.md) | Provides the current, scaled height of a render texture. |
| [ScaledTextureWidth](XR.XRDisplaySubsystem.ScaledTextureWidth.md) | Provides the current, scaled width of a render texture. |
| [SetFocusPlane](XR.XRDisplaySubsystem.SetFocusPlane.md) | Sets a point in 3D space that acts as the focal point of the Scene for this frame. This helps to improve the visual fidelity of content around this point. You must set this value every frame. Note that specifying body-locked content in focus improves the fidelity of body-locked content at the expense of content not locked to the body. This is especially apparent when the user moves. |
| [SetMSAALevel](XR.XRDisplaySubsystem.SetMSAALevel.md) | Set MSAA level for the DisplaySubsystem's render texture. |
| [SetPreferredMirrorBlitMode](XR.XRDisplaySubsystem.SetPreferredMirrorBlitMode.md) | Override the XR display's preferred mirror blit mode from the script. |
| [TryGetAppGPUTimeLastFrame](XR.XRDisplaySubsystem.TryGetAppGPUTimeLastFrame.md) | Retrieves the time the GPU has spent on executing commands from the application's last frame, as reported by the XR Plugin. Measured in seconds. |
| [TryGetCompositorGPUTimeLastFrame](XR.XRDisplaySubsystem.TryGetCompositorGPUTimeLastFrame.md) | Retrieves the amount of time that the GPU spent executing the compositor renderer during the last frame, as reported by the XR Plugin. Measured in seconds. |
| [TryGetDisplayRefreshRate](XR.XRDisplaySubsystem.TryGetDisplayRefreshRate.md) | Retrieves the refresh rate of the display as reported by the XR Plugin. |
| [TryGetDroppedFrameCount](XR.XRDisplaySubsystem.TryGetDroppedFrameCount.md) | Retrieves the number of dropped frames reported by the XR Plugin. |
| [TryGetFramePresentCount](XR.XRDisplaySubsystem.TryGetFramePresentCount.md) | Retrieves the number of times the current frame has been drawn to the device as reported by the XR Plugin. |
| [TryGetMotionToPhoton](XR.XRDisplaySubsystem.TryGetMotionToPhoton.md) | Retrieves the motion-to-photon value as reported by the XR Plugin. |

### Events

| Event | Description |
| --- | --- |
| [displayFocusChanged](XR.XRDisplaySubsystem-displayFocusChanged.md) | Event sent when XR display focus changes. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [running](IntegratedSubsystem-running.md) | Whether or not the subsystem is running. |

### Public Methods

| Method | Description |
| --- | --- |
| [Destroy](IntegratedSubsystem.Destroy.md) | Destroys this instance of a subsystem. |
| [Start](IntegratedSubsystem.Start.md) | Starts an instance of a subsystem. |
| [Stop](IntegratedSubsystem.Stop.md) | Stops an instance of a subsystem. |
