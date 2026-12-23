---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Reporting.CommonRoles-engineLibrary.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Reporting.CommonRoles-engineLibrary.html"
source_sha256: cc9314d5c4ab5ae9b196823b04739ac6f910db76f01ca0a8997441d7e1b491f0
---

# [CommonRoles](Build.Reporting.CommonRoles.md).engineLibrary

## Declaration

```csharp
public static string engineLibrary;
```

### Description

The [BuildFile.role](Build.Reporting.BuildFile-role.md) value of the main Unity runtime when it is built as a separate library.

On most platforms, the Unity runtime is also the main executable for the player, but on some platforms it is split into a separate file, allowing the main executable to be smaller and more easily customized.
