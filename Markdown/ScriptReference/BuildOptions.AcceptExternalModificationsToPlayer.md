---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildOptions.AcceptExternalModificationsToPlayer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildOptions.AcceptExternalModificationsToPlayer.html"
source_sha256: eb9b80f4cc650cfdf7aad067cce5045cd7acb7eba2ab67993be2f33b4c1983a1
---

# [BuildOptions](BuildOptions.md).AcceptExternalModificationsToPlayer

## Declaration

```csharp

```

### Description

Appends to an existing Xcode (iOS) project during the build process.

This preserves any changes made to the existing Xcode project settings. With the IL2CPP scripting backend, this setting also allows incremental builds of the generated C++ code to work in Xcode. Appending to Xcode projects is supported only on macOS and Windows platforms. This option applies to iOS builds; for similar behavior on Android, use [EditorUserBuildSettings.exportAsGoogleAndroidProject](EditorUserBuildSettings-exportAsGoogleAndroidProject.md) instead.  
  
Additional resources: [BuildPipeline.BuildPlayer](BuildPipeline.BuildPlayer.md).
