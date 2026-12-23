---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-vulkanNumSwapchainBuffers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-vulkanNumSwapchainBuffers.html"
source_sha256: 207de11de74a510ac63c134d228021d39477d759c47f721d77cb9ca2ac7c7653
---

# [PlayerSettings](PlayerSettings.md).vulkanNumSwapchainBuffers

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static uint vulkanNumSwapchainBuffers;
```

### Description

Set the number of swapchain buffers used when rendering with Vulkan.

The swapchain manages the sequence of images that are presented to the display.  
  
Valid range: `2-3` buffers. The default value is `3`.

- `2`: Lowers latency but requires precise synchronization between rendering and presentation. Frame stuttering might occur if the renderer can't match the display refresh rate.
- `3`: Provides better frame pacing and more consistent performance, at the cost of slightly higher latency.

**Note**: In the Editor, this value is always locked to `3` during Play mode to ensure stable playback while editing. The setting is applied in builds and when not in Play mode.
