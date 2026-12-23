---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildAssetBundlesParameters-subtarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildAssetBundlesParameters-subtarget.html"
source_sha256: db717526a9c688ae2bccf547d975d33503e2774be45c0cdf88c92bd70c05695b
---

# [BuildAssetBundlesParameters](BuildAssetBundlesParameters.md).subtarget

## Declaration

```csharp
public int subtarget;
```

### Description

The subtarget to build. (optional)

For certain platforms, setting a non-zero value for this property can modify the build behaviour.  
  
Both this property and [BuildAssetBundlesParameters.targetPlatform](BuildAssetBundlesParameters-targetPlatform.md) should remain unset to automatically use the target and subtarget as defined in the current Build Profile.  
  
The valid values for this property correspond to target-specific enums, which are cast to ints. Examples of these enums include [StandaloneBuildSubtarget](StandaloneBuildSubtarget.md), [MobileTextureSubtarget](MobileTextureSubtarget.md), [WebGLTextureSubtarget](WebGLTextureSubtarget.md) and [XboxBuildSubtarget](XboxBuildSubtarget.md).  
  
Usage examples:

- For building a headless server, when building for [BuildTarget.StandaloneWindows](BuildTarget.StandaloneWindows.md), [BuildTarget.StandaloneOSX](BuildTarget.StandaloneOSX.md) or [BuildTarget.StandaloneLinux64](BuildTarget.StandaloneLinux64.md), specify [StandaloneBuildSubtarget.Server](StandaloneBuildSubtarget.Server.md) (numeric value 1).
- For ETC2 texture compression, when building for [BuildTarget.Android](BuildTarget.Android.md), or another mobile platform, specify [MobileTextureSubtarget.ETC2](MobileTextureSubtarget.ETC2.md) (numeric value 5).

Additional resources: [BuildPlayerOptions.subtarget](BuildPlayerOptions-subtarget.md), [EditorUserBuildSettings.standaloneBuildSubtarget](EditorUserBuildSettings-standaloneBuildSubtarget.md), [EditorUserBuildSettings.androidBuildSubtarget](EditorUserBuildSettings-androidBuildSubtarget.md), [EditorUserBuildSettings.webGLBuildSubtarget](EditorUserBuildSettings-webGLBuildSubtarget.md).
