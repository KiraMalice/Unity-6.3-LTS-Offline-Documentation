---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetGraphicsAPIs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetGraphicsAPIs.html"
source_sha256: ac0feb6998691d78aadfeaa3908d5e42a65e138db53b894f5e41b785d470b5cf
---

# [PlayerSettings](PlayerSettings.md).SetGraphicsAPIs

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetGraphicsAPIs(BuildTarget platform,
GraphicsDeviceType[] apis);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platform | Platform to set APIs for. |
| apis | Array of graphics APIs. |

### Description

Sets the graphics APIs used on a build platform.

By default each platform is using "automatic" graphics API detection and picks the best available one (see [SetUseDefaultGraphicsAPIs](PlayerSettings.SetUseDefaultGraphicsAPIs.md)). However it is possible to change that to explicitly limit the graphics APIs used. The passed APIs will be tried in the order they are given, and first available one will be used.  
  
Additional resources: [GetGraphicsAPIs](PlayerSettings.GetGraphicsAPIs.md), [SetUseDefaultGraphicsAPIs](PlayerSettings.SetUseDefaultGraphicsAPIs.md), [GetUseDefaultGraphicsAPIs](PlayerSettings.GetUseDefaultGraphicsAPIs.md).
