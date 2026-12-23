---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildPlayerOptions-options.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildPlayerOptions-options.html"
source_sha256: d52affdae35d64bdf159fc389f647d7444437465451e2d4f9b0383e7b7e1591d
---

# [BuildPlayerOptions](BuildPlayerOptions.md).options

## Declaration

```csharp
public BuildOptions options;
```

### Description

The [BuildOptions](BuildOptions.md) flags to apply when building the Player.

Set this property to a bitwise combination of [BuildOptions](BuildOptions.md) values before you pass [BuildPlayerOptions](BuildPlayerOptions.md) to [BuildPipeline.BuildPlayer](BuildPipeline.BuildPlayer.md). For example, set `options = BuildOptions.Development | BuildOptions.AutoRunPlayer` to create a development build and run it automatically after the build completes.
