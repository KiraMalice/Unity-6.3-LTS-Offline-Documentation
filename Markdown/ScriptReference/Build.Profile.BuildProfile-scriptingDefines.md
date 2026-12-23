---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Profile.BuildProfile-scriptingDefines.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Profile.BuildProfile-scriptingDefines.html"
source_sha256: 7da010dcbbe7a98b24d9c6229a4e8b82ca256caa8a3bc792e75a454ba0d6282b
---

# [BuildProfile](Build.Profile.BuildProfile.md).scriptingDefines

## Declaration

```csharp
public string[] scriptingDefines;
```

### Description

Lists the user-specified script compilation defines in the build profile.

Player and Editor scripts include these script compilation defines only if the build profile is active. Unity serializes the defines in the build profile asset, so each profile holds its own set. Edit them through this property or in the **Scripting Defines** section of the **Build Profiles** window.  
  
These defines add to the symbols stored in the Player settings instead of replacing them. [PlayerSettings.GetScriptingDefineSymbols](PlayerSettings.GetScriptingDefineSymbols.md) returns the Player settings symbols only, so read this property to get the symbols that the profile contributes. Additional resources: [PlayerSettings](PlayerSettings.md).
