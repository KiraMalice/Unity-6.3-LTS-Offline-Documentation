---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildPlayerOptions-scenes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildPlayerOptions-scenes.html"
source_sha256: e68e26e6d15b5d395fd2f75d8ff30f13f1b1b3c0440ddceded4b945b5da43cbc
---

# [BuildPlayerOptions](BuildPlayerOptions.md).scenes

## Declaration

```csharp
public string[] scenes;
```

### Description

The Scenes to be included in the build.

If empty, the currently open Scene will be built. Paths are relative to the project folder, for example "Assets/MyLevels/MyScene.unity". If any scene is currently open and has unsaved changes, the editor will ask the user to save these changes before building - or save changes automatically, if [Application.isBatchMode](Application-isBatchMode.md) is true.
Additional resources: [EditorBuildSettings.scenes](EditorBuildSettings-scenes.md).
