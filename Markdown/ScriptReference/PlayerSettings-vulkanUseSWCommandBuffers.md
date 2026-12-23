---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-vulkanUseSWCommandBuffers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-vulkanUseSWCommandBuffers.html"
source_sha256: 7848eed05e9cd17d5715b5a02ae43f71ea15b9e1a3193a630f0e510f3ca01392
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).vulkanUseSWCommandBuffers

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 

public static bool vulkanUseSWCommandBuffers;
```

### Description

Use software command buffers for building rendering commands on Vulkan.

If this setting is disabled, all rendering commands are built into secondary command buffers, one per each graphics job. If enabled, all rendering commands are instead serialized into a software buffer, and a separate thread is used to build a single primary command buffer based on that information.  
  
Note: this setting is only intended to correct a specific issue when displaying [IMGUI](../Manual/GUIScriptingGuide.md) in a project that uses linear color space. If you are using IMGUI in a linear color space project, your IMGUI graphics will be drawn incorrectly (their color will appear washed out). This setting corrects that problem, but at a performance cost. On desktop platforms this cost may not be noticable, but it is particularly significant on mobile platforms with tile-based GPUs.  
  
The best way to avoid this issue, instead of enabling this setting, is to use the [Canvas-based UI system](../Manual/UISystem.md) in your game instead of IMGUI. IMGUI is not intended for in-game UI, it is mainly intended for creating UI in the editor.
