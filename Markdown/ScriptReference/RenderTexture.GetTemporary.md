---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture.GetTemporary.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture.GetTemporary.html"
source_sha256: 9396baaaea9a72e27167dc235ce154d9fde3bde760521cae2a03b1cf2022f917
---

# [RenderTexture](RenderTexture.md).GetTemporary

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public static RenderTexture GetTemporary(RenderTextureDescriptor desc);
```

## Declaration

```csharp
public static RenderTexture GetTemporary(int width,
int height,
int depthBuffer = 0,
RenderTextureFormat format = RenderTextureFormat.Default,
RenderTextureReadWrite readWrite = RenderTextureReadWrite.Default,
int antiAliasing = 1,
RenderTextureMemoryless memorylessMode = RenderTextureMemoryless.None,
VRTextureUsage vrUsage = VRTextureUsage.None,
bool useDynamicScale = false);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | Width in pixels. |
| height | Height in pixels. |
| depthBuffer | Depth buffer bits (0, 16 or 24). Note that only 24 bit depth has stencil buffer. |
| format | Render texture format. |
| readWrite | Color space conversion mode. |
| antiAliasing | Number of antialiasing samples to store in the texture. Valid values are 1, 2, 4, and 8. Throws an exception if any other value is passed. |
| memorylessMode | Render texture memoryless mode. |
| vrUsage | How Unity uses the RenderTexture as a VR eye texture. The default is [VRTextureUsage.None](VRTextureUsage.None.md). |
| useDynamicScale | Determines whether Unity scales the render texture using [dynamic resolution](../Manual/DynamicResolution.md). The default is `false`. |
| desc | Use this RenderTextureDesc for the settings when creating the temporary RenderTexture. |

### Description

Allocate a temporary render texture.

This function is optimized for when you need a quick RenderTexture to do some temporary calculations.
Release it using [ReleaseTemporary](RenderTexture.ReleaseTemporary.md) as soon as you're done with it, so another call can
start reusing it if needed.  
  
Internally Unity keeps a pool of temporary render textures, so a call to GetTemporary most often
just returns an already created one (if the size and format matches). These temporary render textures
are actually destroyed when they aren't used for a couple of frames.  
  
If you are doing a series of post-processing "blits", it's best for performance to get and release
a temporary render texture for each blit, instead of getting one or two render textures upfront and reusing
them. This is mostly beneficial for mobile (tile-based) and multi-GPU systems: GetTemporary will internally
do a [DiscardContents](RenderTexture.DiscardContents.md) call which helps to avoid costly restore operations on the previous
render texture contents.  
  
You can not depend on any particular contents of the RenderTexture you get from GetTemporary function.
It might be garbage, or it might be cleared to some color, depending on the platform.  
  
Additional resources: [ReleaseTemporary](RenderTexture.ReleaseTemporary.md).
