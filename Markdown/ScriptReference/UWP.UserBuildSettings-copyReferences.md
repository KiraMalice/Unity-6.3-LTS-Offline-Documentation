---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UWP.UserBuildSettings-copyReferences.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UWP.UserBuildSettings-copyReferences.html"
source_sha256: 7ad679db9e7d4a75c60cbaa4f35dc2295cc756bb491bf32272a544d6f7e3937e
---

# [UserBuildSettings](UWP.UserBuildSettings.md).copyReferences

## Declaration

```csharp
public static bool copyReferences;
```

### Description

Enable this setting to copy Unity engine library references from the Unity install path to the generated solution.

Your built project requires references to Unity engine libraries. These can either be copied into your built project, or referenced from your local Unity installation path.  
  
If you enable this setting, Unity copies those engine libraries into the built project, making the built project portable and self-contained. If you disable this setting, Unity adds links from your build to the engine libraries within your local Unity installation path, which saves disk space but makes your build depend on your local Unity installation path.
