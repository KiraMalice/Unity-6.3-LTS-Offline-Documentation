---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetGraphicsAPIs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetGraphicsAPIs.html"
source_sha256: 32b445ef19ef78ec0c4077ebb04e2d6963e06fa486cc7374f4845d8fbc4c3726
---

# [PlayerSettings](PlayerSettings.md).GetGraphicsAPIs

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static GraphicsDeviceType[] GetGraphicsAPIs(BuildTarget platform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platform | Platform to get APIs for. |

### Returns

**GraphicsDeviceType[]**
Array of graphics APIs.

### Description

Get graphics APIs to be used on a build platform.

By default each platform is using "automatic" graphics API detection and picks the best available one (see [GetUseDefaultGraphicsAPIs](PlayerSettings.GetUseDefaultGraphicsAPIs.md)). However it is possible to change that to explicitly limit the graphics APIs used via [SetGraphicsAPIs](PlayerSettings.SetGraphicsAPIs.md).  
  
Additional resources: [SetGraphicsAPIs](PlayerSettings.SetGraphicsAPIs.md), [SetUseDefaultGraphicsAPIs](PlayerSettings.SetUseDefaultGraphicsAPIs.md), [GetUseDefaultGraphicsAPIs](PlayerSettings.GetUseDefaultGraphicsAPIs.md).
