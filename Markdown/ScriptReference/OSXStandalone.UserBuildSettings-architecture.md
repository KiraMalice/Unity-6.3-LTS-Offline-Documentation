---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/OSXStandalone.UserBuildSettings-architecture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/OSXStandalone.UserBuildSettings-architecture.html"
source_sha256: f287680e05c8cafb7bf11e693f71b1cb43b208673e3bd46be584e35e8eacdc5d
---

# [UserBuildSettings](OSXStandalone.UserBuildSettings.md).architecture

## Declaration

```csharp
public static Build.OSArchitecture architecture;
```

### Description

Set the desired target architecture to use for your macOS build.

Use `UserBuildSettings.architecture` to select the type of CPU architecture you wish to target. For example, use `UnityEditor.OSXStandalone.UserBuildSettings.architecture = UnityEditor.Build.OSArchitecture.x64` to target Intel based CPU architecture.

```csharp
using UnityEditor;
using UnityEngine;
[InitializeOnLoad]
public class MacArchitectureSettings
{
    static MacArchitectureSettings()
    {
        #if UNITY_EDITOR && UNITY_STANDALONE_OSX
            // Print current architecture
            Debug.Log("Current Architecture: " + UnityEditor.OSXStandalone.UserBuildSettings.architecture);

            // Target Intel x64 only
            UnityEditor.OSXStandalone.UserBuildSettings.architecture = UnityEditor.Build.OSArchitecture.x64;

            // Target Apple Silicon (ARM64) only
            //UnityEditor.OSXStandalone.UserBuildSettings.architecture = UnityEditor.Build.OSArchitecture.ARM64;

            // Target Universal build (both x64 and ARM64)
            //UnityEditor.OSXStandalone.UserBuildSettings.architecture = UnityEditor.Build.OSArchitecture.x64ARM64;

            Debug.Log("New Architecture: " + UnityEditor.OSXStandalone.UserBuildSettings.architecture);
        #endif
    }
}
```
