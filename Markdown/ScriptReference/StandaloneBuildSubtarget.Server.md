---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StandaloneBuildSubtarget.Server.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StandaloneBuildSubtarget.Server.html"
source_sha256: ac366c7e220df520b205174cef652176c2d2b86d84ba83bbbb765a080480b029
---

# [StandaloneBuildSubtarget](StandaloneBuildSubtarget.md).Server

## Declaration

```csharp

```

### Description

Uses a player build optimized to run as a headless server.

When `StandaloneBuildSubtarget.Server` is selected, Unity compiles the standalone player for each target platform as follows:  
  
**MacOS Player:** Compiled as a standard console application.  
  
**Windows Player:** Compiled with `/System:Console` and runs as a standard Windows console application.  
  
**Linux Player:** Compiled as a standard console application.  
  
Unity defines `UNITY_SERVER` when it compiles scripts for a dedicated server build.
