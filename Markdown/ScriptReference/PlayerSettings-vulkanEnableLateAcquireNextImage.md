---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-vulkanEnableLateAcquireNextImage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-vulkanEnableLateAcquireNextImage.html"
source_sha256: 6604f6ae56ff1635e18570ccea989facb211996516abaace83a9d740d60e7a86
---

# [PlayerSettings](PlayerSettings.md).vulkanEnableLateAcquireNextImage

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool vulkanEnableLateAcquireNextImage;
```

### Description

Delays acquiring the swapchain image until after the frame is rendered.

If enabled, the Vulkan renderer delays acquiring the backbuffer until after it renders the frame. The Vulkan renderer will use a staging image to achieve this.
Enabling this setting causes an extra blit when presenting the backbuffer. This setting can also cause some performance degradation, especially on tile-based GPUs.
