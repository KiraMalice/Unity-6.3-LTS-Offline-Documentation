---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-assemblyVersionValidation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-assemblyVersionValidation.html"
source_sha256: 73a05c8582c2e6631b9faa3adb2a9a3079df986174bd0051d1a8debe671f83de
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).assemblyVersionValidation

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 

public static bool assemblyVersionValidation;
```

### Description

Set to true to exact version matching for strong named assemblies.

By default, Mono resolves strong named assemblies by exact version matching. As such, sometimes you might encounter errors when Mono searches for an exact version that doesn't exist. Disable this setting to make Mono ignore version matching.
