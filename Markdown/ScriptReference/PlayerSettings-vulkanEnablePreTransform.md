---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-vulkanEnablePreTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-vulkanEnablePreTransform.html"
source_sha256: 1222f624f085799c17f239dfeacfbe467bb64ac194c95dfde8dcddf81be56bfa
---

# [PlayerSettings](PlayerSettings.md).vulkanEnablePreTransform

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool vulkanEnablePreTransform;
```

### Description

Applies the display rotation during rendering.

When this option is enabled, Unity rotates your content when rendering to the framebuffer. Most Android phones typically use portrait as their native display orientation. If your application needs to display in a different orientation, content rotation occurs in a separate step. The operating system performs the rotation using the GPU or dedicated hardware.  
  
\*\*Note:\*\* this setting is only supported by Android and has no effect on other platforms.
