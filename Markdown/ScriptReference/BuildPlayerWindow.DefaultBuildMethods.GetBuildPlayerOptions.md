---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildPlayerWindow.DefaultBuildMethods.GetBuildPlayerOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildPlayerWindow.DefaultBuildMethods.GetBuildPlayerOptions.html"
source_sha256: 29677ef1b0b4db0219a941fa9a9b289479551e7f10e3470333b0a34b095896b8
---

# [BuildPlayerWindow.DefaultBuildMethods](BuildPlayerWindow.DefaultBuildMethods.md).GetBuildPlayerOptions

## Declaration

```csharp
public static BuildPlayerOptions GetBuildPlayerOptions(BuildPlayerOptions defaultBuildPlayerOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| defaultBuildPlayerOptions | Default options. |

### Returns

**BuildPlayerOptions**
The calculated [BuildPlayerOptions](BuildPlayerOptions.md).

### Description

The built-in, default handler for calculating build player options. Can be used to provide default functionality in a custom build player window.
