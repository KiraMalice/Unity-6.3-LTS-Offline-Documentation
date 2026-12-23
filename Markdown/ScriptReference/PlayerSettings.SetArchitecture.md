---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetArchitecture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetArchitecture.html"
source_sha256: 9aca8716914cc05f4a11572be34fe9ebce04c215fe7fcd82d233c74483bbaaf1
---

# [PlayerSettings](PlayerSettings.md).SetArchitecture

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetArchitecture(Build.NamedBuildTarget buildTarget,
int architecture);
```

## Declaration

```csharp
Obsolete 


public static void SetArchitecture(BuildTargetGroup targetGroup,
int architecture);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |
| architecture | The architecture as an integer. |

### Description

Sets the target CPU architecture for the build target.

This setting applies to iOS, tvOS, and visionOS platforms only. Other platforms use their own architecture APIs.  
  
**Architecture values:**   
`0` — 32-bit ARMv7 (deprecated)   
`1` — 64-bit ARM64 (default)   
`2` — Universal (ARMv7 and ARM64)  
  
BuildTargetGroup is marked for deprecation in the future. Use [NamedBuildTarget](Build.NamedBuildTarget.md) instead.  
  
Additional resources: [PlayerSettings.Android.targetArchitectures](PlayerSettings.Android-targetArchitectures.md) (Android), `WindowsStandalone.UserBuildSettings.architecture` (Windows), `OSXStandalone.UserBuildSettings.architecture` (macOS), `LinuxStandalone.UserBuildSettings.architecture` (Linux).
