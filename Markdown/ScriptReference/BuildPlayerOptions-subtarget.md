---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildPlayerOptions-subtarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildPlayerOptions-subtarget.html"
source_sha256: 6624218913d7e717aeec9483e980de622a0462635660cf3bcbbfc9803f684862
---

# [BuildPlayerOptions](BuildPlayerOptions.md).subtarget

## Declaration

```csharp
public int subtarget;
```

### Description

The Subtarget to build.

For certain platforms, setting a non-zero value for this property can modify the build behaviour.  
  
Both this property and [BuildPlayerOptions.target](BuildPlayerOptions-target.md) should remain unset to automatically use the target and subtarget as defined in the current Build Profile.  
  
The valid values for this property correspond to target-specific enums, which are cast to ints. Examples of these enums include [StandaloneBuildSubtarget](StandaloneBuildSubtarget.md), [MobileTextureSubtarget](MobileTextureSubtarget.md), [WebGLTextureSubtarget](WebGLTextureSubtarget.md) and [XboxBuildSubtarget](XboxBuildSubtarget.md).  
  
Usage examples:

- For building a headless server, when building for [BuildTarget.StandaloneWindows](BuildTarget.StandaloneWindows.md), [BuildTarget.StandaloneOSX](BuildTarget.StandaloneOSX.md) or [BuildTarget.StandaloneLinux64](BuildTarget.StandaloneLinux64.md), specify [StandaloneBuildSubtarget.Server](StandaloneBuildSubtarget.Server.md) (numeric value 1).
- For ETC2 texture compression, when building for [BuildTarget.Android](BuildTarget.Android.md), or another mobile platform, specify [MobileTextureSubtarget.ETC2](MobileTextureSubtarget.ETC2.md) (numeric value 5).

Additional resources: [BuildAssetBundlesParameters.subtarget](BuildAssetBundlesParameters-subtarget.md), [EditorUserBuildSettings.standaloneBuildSubtarget](EditorUserBuildSettings-standaloneBuildSubtarget.md), [EditorUserBuildSettings.androidBuildSubtarget](EditorUserBuildSettings-androidBuildSubtarget.md), [EditorUserBuildSettings.webGLBuildSubtarget](EditorUserBuildSettings-webGLBuildSubtarget.md).
