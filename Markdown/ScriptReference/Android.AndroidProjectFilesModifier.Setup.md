---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidProjectFilesModifier.Setup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidProjectFilesModifier.Setup.html"
source_sha256: ca76cd6864c20d17b4014e03694634b3132603edc74586234e5d88cc0523802e
---

# [AndroidProjectFilesModifier](Android.AndroidProjectFilesModifier.md).Setup

## Declaration

```csharp
public Android.AndroidProjectFilesModifierContext Setup();
```

### Description

A callback for setting up prerequisites for modifying custom Android Gradle project files.

You must use `Setup` if your [AndroidProjectFilesModifier.OnModifyAndroidProjectFiles](Android.AndroidProjectFilesModifier.OnModifyAndroidProjectFiles.md) callback depends on external dependencies such as an asset or any other file, or if it produces new files, such as custom Gradle project files.  
  
This callback should not do any modifications or produce any files by itself.
