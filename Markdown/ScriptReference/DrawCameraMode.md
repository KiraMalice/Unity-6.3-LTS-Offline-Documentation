---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DrawCameraMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DrawCameraMode.html"
source_sha256: c0af36f68771c1ecc8d5bf2e98f7b535bccab7a8be58942aba95bb2dccfc77cd
---

# DrawCameraMode

enumeration

## Declaration

```csharp

```

### Description

Drawing modes for [Handles.DrawCamera](Handles.DrawCamera.md).

### Properties

| Property | Description |
| --- | --- |
| [UserDefined](DrawCameraMode.UserDefined.md) | A custom mode defined by the user. |
| [Normal](DrawCameraMode.Normal.md) | Draw the camera like it would be drawn in-game. This uses the clear flags of the camera. |
| [Textured](DrawCameraMode.Textured.md) | Draw the camera textured with selection wireframe and no background clearing. |
| [Wireframe](DrawCameraMode.Wireframe.md) | Draw the camera in wireframe and no background clearing. |
| [TexturedWire](DrawCameraMode.TexturedWire.md) | Draw the camera where all objects have a wireframe overlay. and no background clearing. |
| [ShadowCascades](DrawCameraMode.ShadowCascades.md) | The camera is set to draw directional light shadow map cascades. |
| [RenderPaths](DrawCameraMode.RenderPaths.md) | The camera is set to draw color coded render paths. |
| [AlphaChannel](DrawCameraMode.AlphaChannel.md) | The camera is set to display the alpha channel of the rendering. |
| [Overdraw](DrawCameraMode.Overdraw.md) | The camera is set to display Scene overdraw, with brighter colors indicating more overdraw. |
| [Mipmaps](DrawCameraMode.Mipmaps.md) | The camera is set to display the texture resolution, with a red tint indicating resolution that is too high, and a blue tint indicating texture sizes that could be higher. |
| [DeferredDiffuse](DrawCameraMode.DeferredDiffuse.md) | Draw diffuse color of Deferred Shading G-buffer. |
| [DeferredSpecular](DrawCameraMode.DeferredSpecular.md) | Draw specular color of Deferred Shading G-buffer. |
| [DeferredSmoothness](DrawCameraMode.DeferredSmoothness.md) | Draw smoothness value of Deferred Shading G-buffer. |
| [DeferredNormal](DrawCameraMode.DeferredNormal.md) | Draw world space normal of Deferred Shading G-buffer. |
| [RealtimeCharting](DrawCameraMode.RealtimeCharting.md) | Draw objects with different colors for each real-time chart (UV island). |
| [Systems](DrawCameraMode.Systems.md) | Draw objects with different color for each GI system. |
| [RealtimeAlbedo](DrawCameraMode.RealtimeAlbedo.md) | Draw objects with the Enlighten Realtime Global Illumination albedo component only. |
| [RealtimeEmissive](DrawCameraMode.RealtimeEmissive.md) | Draw objects with the Enlighten Realtime Global Illumination emission component only. |
| [RealtimeIndirect](DrawCameraMode.RealtimeIndirect.md) | Draw objects with the Enlighten Realtime Global Illumination indirect light only. |
| [RealtimeDirectionality](DrawCameraMode.RealtimeDirectionality.md) | Draw objects with the Enlighten Realtime Global Illumination directionality component only. |
| [BakedLightmap](DrawCameraMode.BakedLightmap.md) | Draw objects with the baked lightmap only. |
| [Clustering](DrawCameraMode.Clustering.md) | Draw with different colors for each cluster. |
| [LitClustering](DrawCameraMode.LitClustering.md) | Draw lit clusters. |
| [ValidateAlbedo](DrawCameraMode.ValidateAlbedo.md) | The camera is set to draw a physically based, albedo validated rendering. |
| [ValidateMetalSpecular](DrawCameraMode.ValidateMetalSpecular.md) | The camera is set to draw a physically based, metal or specular validated rendering. |
| [ShadowMasks](DrawCameraMode.ShadowMasks.md) | The camera is set to display colored ShadowMasks, coloring light gizmo with the same color. |
| [LightOverlap](DrawCameraMode.LightOverlap.md) | The camera is set to show in red static lights that fall back to 'static' because more than four light volumes are overlapping. |
| [BakedAlbedo](DrawCameraMode.BakedAlbedo.md) | Draw objects with the baked albedo component only. |
| [BakedEmissive](DrawCameraMode.BakedEmissive.md) | Draw objects with the baked emission component only. |
| [BakedDirectionality](DrawCameraMode.BakedDirectionality.md) | Draw objects with the baked directionality component only. |
| [BakedTexelValidity](DrawCameraMode.BakedTexelValidity.md) | Draw objects with baked texel validity only. |
| [BakedIndices](DrawCameraMode.BakedIndices.md) | Draw objects with baked indices only. |
| [BakedCharting](DrawCameraMode.BakedCharting.md) | Draw objects with different colors for each baked chart (UV island). |
| [SpriteMask](DrawCameraMode.SpriteMask.md) | The camera is set to display SpriteMask and SpriteRenderer with SpriteRenderer.maskInteraction set. |
| [BakedUVOverlap](DrawCameraMode.BakedUVOverlap.md) | Draw objects with overlapping lightmap texels highlighted. |
| [TextureStreaming](DrawCameraMode.TextureStreaming.md) | The camera is set to run in texture streaming debug mode. |
| [BakedLightmapCulling](DrawCameraMode.BakedLightmapCulling.md) | Draw objects with visible lightmap texels highlighted. |
| [GIContributorsReceivers](DrawCameraMode.GIContributorsReceivers.md) | Draw Mesh Renderers and Terrains in different colors to show their StaticEditorFlags.ContributeGI / ReceiveGI properties. With default colors: Yellow means 'ContributeGI' is off. Blue means that 'ContributeGI' is on and the object receives GI from lightmaps. Additional resources: ReceiveGI.Lightmaps Red means that 'ContributeGI' is on, but that the object receives GI from Light Probes instead. Additional resources: ReceiveGI.LightProbes.All colors can be adjusted under Preferences > Colors. |
