---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Reporting.CommonRoles-streamingResourceFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Reporting.CommonRoles-streamingResourceFile.html"
source_sha256: c17d2193be184762d1a79f1995fa0b5beb4140b4db066ac92a13e7d387de5bfe
---

# [CommonRoles](Build.Reporting.CommonRoles.md).streamingResourceFile

## Declaration

```csharp
public static string streamingResourceFile;
```

### Description

The [BuildFile.role](Build.Reporting.BuildFile-role.md) value of a file that contains streaming resource data.

For example, when a texture is packed into a build, only metadata about the texture is packed into the [CommonRoles.sharedAssets](Build.Reporting.CommonRoles-sharedAssets.md) file - the actual content of the texture is packed into a streamingResourceFile, where it can be streamed into memory asynchronously at runtime.
