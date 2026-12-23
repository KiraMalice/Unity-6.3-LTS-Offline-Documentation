---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildPipeline.GetPlaybackEngineDirectory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildPipeline.GetPlaybackEngineDirectory.html"
source_sha256: 25dcfe8980712ad67946c098c0c4ea5a48afb11d72653d1cc5fe47e4cd6da5f4
---

# [BuildPipeline](BuildPipeline.md).GetPlaybackEngineDirectory

## Declaration

```csharp
public static string GetPlaybackEngineDirectory(BuildTarget target,
BuildOptions options);
```

## Declaration

```csharp
public static string GetPlaybackEngineDirectory(BuildTargetGroup buildTargetGroup,
BuildTarget target,
BuildOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | Build target. |
| options | Build options. |
| buildTargetGroup | Build target group. |

### Description

Returns the path of a player directory. For ex., Editor\Data\PlaybackEngines\AndroidPlayer.

In some cases the player directory path can be affected by [BuildOptions.Development](BuildOptions.Development.md).
