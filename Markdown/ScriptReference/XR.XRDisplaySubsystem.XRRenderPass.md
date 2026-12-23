---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.XRRenderPass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.XRRenderPass.html"
source_sha256: dd74c7dbcd31718cfb6ca9191b1b2a171686347a8cb8b672d59b8625bfd123de
---

# XRRenderPass

struct in
UnityEngine.XR

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

Contains configuration parameters about which view into the Scene the renderer should rasterize, and a render target (which can be a texture array) for the result of the rasterization.

An XRRenderPass can contain more than one [XRRenderParameter](XR.XRDisplaySubsystem.XRRenderParameter.md) (viewpoints that the render pipeline renders to the output texture as either different viewports or texture array slices). The render pipeline must query each child [XRRenderParameter](XR.XRDisplaySubsystem.XRRenderParameter.md) via [GetRenderParameter](XR.XRDisplaySubsystem.XRRenderPass.GetRenderParameter.md). The most optimal way to implement an XRRenderPass is to cull first, and then submit draw calls once for the resulting objects. You can also use techniques such as instanced rendering to optimize XRRenderPasses that contain more than one [XRRenderParameter](XR.XRDisplaySubsystem.XRRenderParameter.md).  
  
XRRenderPass is typically consumed by a scriptable rendering pipeline.

### Properties

| Property | Description |
| --- | --- |
| [cullingPassIndex](XR.XRDisplaySubsystem.XRRenderPass-cullingPassIndex.md) | An index that a render pipeline can pass to XRDisplaySubsystem.GetCullingParameters to obtain culling information. |
| [foveatedRenderingInfo](XR.XRDisplaySubsystem.XRRenderPass-foveatedRenderingInfo.md) | A pointer to a native struct containing platform-specific data for foveated rendering. |
| [hasMotionVectorPass](XR.XRDisplaySubsystem.XRRenderPass-hasMotionVectorPass.md) | A boolean indicating if this render pass contains a motion-vector generation pass. |
| [motionVectorRenderTarget](XR.XRDisplaySubsystem.XRRenderPass-motionVectorRenderTarget.md) | The output render-texture target for the motion-vector generation render pass. |
| [motionVectorRenderTargetDesc](XR.XRDisplaySubsystem.XRRenderPass-motionVectorRenderTargetDesc.md) | The render texture description for the target texture for the motion-vector render pass. |
| [renderPassIndex](XR.XRDisplaySubsystem.XRRenderPass-renderPassIndex.md) | The index of the render pass (originally passed in to XRDisplaySubsystem.GetRenderPass). |
| [renderTarget](XR.XRDisplaySubsystem.XRRenderPass-renderTarget.md) | The output target for the render pass. |
| [renderTargetDesc](XR.XRDisplaySubsystem.XRRenderPass-renderTargetDesc.md) | Descriptor that can be passed to RenderTexture.GetTemporary to create temporary textures that match the XR Display render target. |
| [renderTargetScaledHeight](XR.XRDisplaySubsystem.XRRenderPass-renderTargetScaledHeight.md) | The current, scaled height of the XRRenderPass.renderTarget for this renderPass. |
| [renderTargetScaledWidth](XR.XRDisplaySubsystem.XRRenderPass-renderTargetScaledWidth.md) | The current, scaled width of the XRRenderPass.renderTarget for this renderPass. |
| [shouldFillOutDepth](XR.XRDisplaySubsystem.XRRenderPass-shouldFillOutDepth.md) | When this is false an optimal renderer can avoid resolving the depth buffer. |
| [spaceWarpRightHandedNDC](XR.XRDisplaySubsystem.XRRenderPass-spaceWarpRightHandedNDC.md) | When true, the SpaceWarp motion vector data is in the right-handed normalized device coordinate (NDC) space. When false, the motion vector data is in the left-handed NDC space. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetRenderParameter](XR.XRDisplaySubsystem.XRRenderPass.GetRenderParameter.md) | Gets an XRRenderParameter for a specific XRRenderPass. |
| [GetRenderParameterCount](XR.XRDisplaySubsystem.XRRenderPass.GetRenderParameterCount.md) | The number of XRRenderParameter entries for this XRRenderPass. |
