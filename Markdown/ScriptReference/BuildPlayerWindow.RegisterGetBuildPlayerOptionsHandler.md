---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildPlayerWindow.RegisterGetBuildPlayerOptionsHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildPlayerWindow.RegisterGetBuildPlayerOptionsHandler.html"
source_sha256: bba401d9f7799d772aa7cc884f48adf1d503501d6de588bdc8bcf937a3c8c013
---

# [BuildPlayerWindow](BuildPlayerWindow.md).RegisterGetBuildPlayerOptionsHandler

## Declaration

```csharp
public static void RegisterGetBuildPlayerOptionsHandler(Func<BuildPlayerOptions,BuildPlayerOptions> func);
```

### Parameters

| Parameter | Description |
| --- | --- |
| func | Delegate System.Func that takes a [BuildPlayerOptions](BuildPlayerOptions.md) parameter. The value passed into the delegate will represent default options. The return value will be passed to the default build player handler, or to a custom handler set with [BuildPlayerWindow.RegisterBuildPlayerHandler](BuildPlayerWindow.RegisterBuildPlayerHandler.md). |

### Description

Register a delegate method to calculate [BuildPlayerOptions](BuildPlayerOptions.md) that are passed to the build player handler. Registering a null value will restore default behavior, which is the equivalent of calling [BuildPlayerWindow.DefaultBuildMethods.GetBuildPlayerOptions](BuildPlayerWindow.DefaultBuildMethods.GetBuildPlayerOptions.md).

If this delegate is registered and used in conjunction with the default build player handler, be sure to set [BuildPlayerOptions.scenes](BuildPlayerOptions-scenes.md), [BuildPlayerOptions.locationPathName](BuildPlayerOptions-locationPathName.md), and [BuildPlayerOptions.target](BuildPlayerOptions-target.md) before exiting for the build process to proceed correctly.
