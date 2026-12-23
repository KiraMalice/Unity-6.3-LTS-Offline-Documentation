---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-renderingThreadingMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-renderingThreadingMode.html"
source_sha256: 97e3a908684ee8620941b6b7b004842fae739da1137046944a17da149b73090d
---

# [SystemInfo](SystemInfo.md).renderingThreadingMode

## Declaration

```csharp
public static Rendering.RenderingThreadingMode renderingThreadingMode;
```

### Description

Application's actual rendering threading mode (Read Only).

Rendering threading mode is decided during the Unity application startup, according to the combination of Player Settings [PlayerSettings.MTRendering](PlayerSettings.MTRendering.md), [PlayerSettings.graphicsJobs](PlayerSettings-graphicsJobs.md) and [PlayerSettings.graphicsJobMode](PlayerSettings-graphicsJobMode.md), as well as according to the target platform capabilities.
