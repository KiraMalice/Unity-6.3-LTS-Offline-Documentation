---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSA-vcxProjDefaultLanguage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSA-vcxProjDefaultLanguage.html"
source_sha256: 5534634c37c935d14f16a562ea62a0030d7105bc50d250b1d92dc6233b2d7d9c
---

# [PlayerSettings.WSA](PlayerSettings.WSA.md).vcxProjDefaultLanguage

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static string vcxProjDefaultLanguage;
```

### Description

Sets the XML <defaultLanguage> value specified in the generated Visual Studio project file (.vcxproj). Applies only to the initial file generation, preexisting files will not be modified. When empty 'en-US' will be used.  
  
Only applies to the UWP platform.
