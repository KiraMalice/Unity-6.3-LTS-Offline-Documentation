---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetUseDefaultGraphicsAPIs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetUseDefaultGraphicsAPIs.html"
source_sha256: 73a8376ec0c90b5a858304294eccd2d420bd6861ed07ac9f552b2b33f37a3888
---

# [PlayerSettings](PlayerSettings.md).SetUseDefaultGraphicsAPIs

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetUseDefaultGraphicsAPIs(BuildTarget platform,
bool automatic);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platform | Platform to set the flag for. |
| automatic | Should best available graphics API be used? |

### Description

Should a build platform use automatic graphics API choice.

By default each platform is using "automatic" graphics API detection and picks the best available one. However it is possible to change that to explicitly limit the graphics APIs used, see [SetGraphicsAPIs](PlayerSettings.SetGraphicsAPIs.md).  
  
Additional resources: [GetUseDefaultGraphicsAPIs](PlayerSettings.GetUseDefaultGraphicsAPIs.md), [GetGraphicsAPIs](PlayerSettings.GetGraphicsAPIs.md), [SetGraphicsAPIs](PlayerSettings.SetGraphicsAPIs.md).
