---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadingRateInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadingRateInfo.html"
source_sha256: 85039739dd2d9007123f8eaf57a3775218a3e59b0291a06142e53866dd5dfbdf
---

# ShadingRateInfo

class in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Encapsulate the informations and capabilities related to variable rate shading.  
  
Additional resources: [Variable Rate Shading](../Manual/variable-rate-shading.md).

### Static Properties

| Property | Description |
| --- | --- |
| [availableFragmentSizes](Rendering.ShadingRateInfo-availableFragmentSizes.md) | Get the supported shading rate fragment sizes by the current platform. |
| [graphicsFormat](Rendering.ShadingRateInfo-graphicsFormat.md) | Get the shading rate graphics format used by the current platform. |
| [imageTileSize](Rendering.ShadingRateInfo-imageTileSize.md) | Get the shading rate image tile size used by the current platform. |
| [supportsPerDrawCall](Rendering.ShadingRateInfo-supportsPerDrawCall.md) | Returns true if variable fragment shading rates per draw call are supported by the current graphics card for variable rate shading. Note that this feature is not currently supported in Unity.Additional resources: SystemInfo.supportsVariableRateShading. |
| [supportsPerImageTile](Rendering.ShadingRateInfo-supportsPerImageTile.md) | Returns true if image-based fragment shading rates are supported by the current graphics card for variable rate shading.Additional resources: SystemInfo.supportsVariableRateShading, ShadingRateImage, CommandBuffer.SetShadingRateImage. |

### Static Methods

| Method | Description |
| --- | --- |
| [QueryNativeValue](Rendering.ShadingRateInfo.QueryNativeValue.md) | Get the native graphics API value for ShadingRateFragmentSize. |
