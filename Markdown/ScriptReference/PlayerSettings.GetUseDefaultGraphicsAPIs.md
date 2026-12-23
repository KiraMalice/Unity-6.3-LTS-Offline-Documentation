---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetUseDefaultGraphicsAPIs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetUseDefaultGraphicsAPIs.html"
source_sha256: e5f2908ca15f940433b6a64e6ee53490ca9ca4054a26b4c9d5696fa1d2c9df3a
---

# [PlayerSettings](PlayerSettings.md).GetUseDefaultGraphicsAPIs

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool GetUseDefaultGraphicsAPIs(BuildTarget platform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platform | Platform to get the flag for. |

### Returns

**bool**
Should best available graphics API be used.

### Description

Is a build platform using automatic graphics API choice?

By default each platform is using "automatic" graphics API detection and picks the best available one. However it is possible to change that to explicitly limit the graphics APIs used, see [SetGraphicsAPIs](PlayerSettings.SetGraphicsAPIs.md).  
  
Additional resources: [SetUseDefaultGraphicsAPIs](PlayerSettings.SetUseDefaultGraphicsAPIs.md), [GetGraphicsAPIs](PlayerSettings.GetGraphicsAPIs.md), [SetGraphicsAPIs](PlayerSettings.SetGraphicsAPIs.md).
