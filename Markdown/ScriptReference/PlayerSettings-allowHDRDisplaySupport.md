---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-allowHDRDisplaySupport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-allowHDRDisplaySupport.html"
source_sha256: 5baadbd561167c6d8fb8f57f82cd9bc01e881031526f8280f03ca2b5b2cf6f06
---

# [PlayerSettings](PlayerSettings.md).allowHDRDisplaySupport

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool allowHDRDisplaySupport;
```

### Description

Prepare the application to encode images for an HDR display.

When you enable `allowHDRDisplaySupport`, the application build includes all the resources, such as shaders, that are required to correctly encode the final output for an HDR display.   
  
Disabling this setting also disables [PlayerSettings.useHDRDisplay](PlayerSettings-useHDRDisplay.md) because you cannot use a display in HDR mode without the required resources.   
  
Enable this setting without enabling [PlayerSettings.useHDRDisplay](PlayerSettings-useHDRDisplay.md) if you don't want to use the main display in HDR mode, but do want to use an XR Display in HDR mode.   
  
Additional resources: [PlayerSettings.useHDRDisplay](PlayerSettings-useHDRDisplay.md).
