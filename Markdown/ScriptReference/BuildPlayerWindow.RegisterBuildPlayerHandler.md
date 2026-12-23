---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildPlayerWindow.RegisterBuildPlayerHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildPlayerWindow.RegisterBuildPlayerHandler.html"
source_sha256: 03d0fbd7cc94e25164678f5e5bc3934ae09360614348b680f62100587d0983c8
---

# [BuildPlayerWindow](BuildPlayerWindow.md).RegisterBuildPlayerHandler

## Declaration

```csharp
public static void RegisterBuildPlayerHandler(Action<BuildPlayerOptions> func);
```

### Parameters

| Parameter | Description |
| --- | --- |
| func | Delegate System.Action that takes a BuildPipeline.BuildPlayerOptions parameter. |

### Description

Register a delegate to intercept or override the build process executed with the "Build" and "Build and Run" buttons. Registering a null value will restore default behavior, which is the equivalent of calling [BuildPlayerWindow.DefaultBuildMethods.BuildPlayer](BuildPlayerWindow.DefaultBuildMethods.BuildPlayer.md).
