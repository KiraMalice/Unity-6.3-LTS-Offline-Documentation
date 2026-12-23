---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-vulkanEnableSetSRGBWrite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-vulkanEnableSetSRGBWrite.html"
source_sha256: 89670c69f4ab537f14e7a229a4670b9662748db48906eb04eda3bb5c023eb210
---

# [PlayerSettings](PlayerSettings.md).vulkanEnableSetSRGBWrite

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool vulkanEnableSetSRGBWrite;
```

### Description

Enables the ability to toggle sRGB write mode on Vulkan framebuffers.

In a Linear Color Space workflow, enabling sRGB write mode allows the GPU to automatically perform linear-to-sRGB conversion and ensures that blending operations are mathematically correct. This setting is always enabled in Editor mode.  
This is particularly useful for projects that require parity with OpenGL's `GL_FRAMEBUFFER_SRGB` behavior or for custom rendering pipelines that need to precisely control when gamma correction is applied (e.g., bypassing it for UI overlays or specific post-processing passes).  
  
**Note**: Enabling this setting requires an extra blit operation when presenting the back buffer,
which can lead to performance degradation, particularly on mobile/tile-based GPUs.
It should remain disabled unless your shaders or workflow explicitly require the ability to toggle the sRGB write state.  
  
Additional resources: [Linear Color Space in Unity](../Manual/linear-color-space.md)
