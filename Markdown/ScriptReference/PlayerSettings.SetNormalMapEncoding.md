---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetNormalMapEncoding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetNormalMapEncoding.html"
source_sha256: f3ac3617ab5ac3c5b3c4f60c3b0865cdeebf7b7e71c0f952afc7a2bd3098ca56
---

# [PlayerSettings](PlayerSettings.md).SetNormalMapEncoding

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetNormalMapEncoding(Build.NamedBuildTarget buildTarget,
NormalMapEncoding encoding);
```

## Declaration

```csharp
Obsolete 


public static void SetNormalMapEncoding(BuildTargetGroup platform,
NormalMapEncoding encoding);
```

### Parameters

| Parameter | Description |
| --- | --- |
| encoding | The desired normal map encoding. |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md) (only Android, iOS and tvOS). |
| platform | The platform build target group whose normal map encoding you want to set. |

### Description

Sets the normal map encoding for the given build target.

The normal map encoding is configurable on Android, iOS and tvOS. On all other platforms it is ignored.  
  
BuildTargetGroup is marked for deprecation in the future. Use [NamedBuildTarget](Build.NamedBuildTarget.md) instead.
