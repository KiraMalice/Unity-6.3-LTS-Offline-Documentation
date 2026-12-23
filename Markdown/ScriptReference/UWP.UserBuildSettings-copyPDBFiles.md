---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UWP.UserBuildSettings-copyPDBFiles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UWP.UserBuildSettings-copyPDBFiles.html"
source_sha256: 3072345f7d52adac8696c5dfdb96e18969cbca00a02be4d99346e2a3af6f3d20
---

# [UserBuildSettings](UWP.UserBuildSettings.md).copyPDBFiles

## Declaration

```csharp
public static bool copyPDBFiles;
```

### Description

Enable this setting if you want Unity to copy the PDB files containing debugging symbols to the build folder during the build process.

The PDB files provide extra debugging information about the player and other Unity libraries while debugging your build. Without this option enabled, only debug information for your own scripts is available. This option is disabled by default, and enabling it increases the size of your build.
