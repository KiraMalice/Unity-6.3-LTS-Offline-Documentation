---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CustomRenderTextureUpdateZone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CustomRenderTextureUpdateZone.html"
source_sha256: 24642687b87043b994257434ff69f9c2a74e5d621b523eb2d2ea43c2e916e1c4
---

# CustomRenderTextureUpdateZone

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Structure describing an Update Zone.

UpdateZones are used when updating the full custom render texture is not required. They are defined by a position, a size and a rotation inside the surface of the texture. Multiple Update Zones can be set up in order to update different parts of the texture at the same time.
Additional resources: [CustomRenderTexture](CustomRenderTexture.md).

### Properties

| Property | Description |
| --- | --- |
| [needSwap](CustomRenderTextureUpdateZone-needSwap.md) | If true, and if the texture is double buffered, a request is made to swap the buffers before the next update. Otherwise, the buffers will not be swapped. |
| [passIndex](CustomRenderTextureUpdateZone-passIndex.md) | Shader Pass used to update the Custom Render Texture for this Update Zone. |
| [rotation](CustomRenderTextureUpdateZone-rotation.md) | Rotation of the Update Zone. |
| [updateZoneCenter](CustomRenderTextureUpdateZone-updateZoneCenter.md) | Position of the center of the Update Zone within the Custom Render Texture. |
| [updateZoneSize](CustomRenderTextureUpdateZone-updateZoneSize.md) | Size of the Update Zone. |
