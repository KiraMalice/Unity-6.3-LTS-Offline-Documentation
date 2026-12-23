---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.IProcessSceneWithReport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.IProcessSceneWithReport.html"
source_sha256: 9ee0e9fcc11bdf67b22630616a0e0417b5dc14ace9d17ceece4a4bd264d3b33f
---

# IProcessSceneWithReport

interface in
UnityEditor.Build

  

Implements interfaces:[IOrderedCallback](Build.IOrderedCallback.md)

## Declaration

```csharp

```

### Description

Implement this interface to receive a callback for each scene during the build.

If the scene or related content in the project is unchanged from the previous Player build, Unity doesn't build the scene and instead uses cached Player build data. In this case, the callback isn't called. For more information about build callbacks, refer to [Use build callbacks](../Manual/build-callbacks.md).

### Public Methods

| Method | Description |
| --- | --- |
| [OnProcessScene](Build.IProcessSceneWithReport.OnProcessScene.md) | Implement this method to receive a callback for each scene during the build. |
