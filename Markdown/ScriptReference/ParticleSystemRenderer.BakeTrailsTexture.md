---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRenderer.BakeTrailsTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRenderer.BakeTrailsTexture.html"
source_sha256: e9b9758ca0985a960a7db14b83ff86d4b47cdcfa942a116fb9eab53d2d977999
---

# [ParticleSystemRenderer](ParticleSystemRenderer.md).BakeTrailsTexture

## Declaration

```csharp
public int BakeTrailsTexture(ref Texture2D verticesTexture,
ref Texture2D indicesTexture,
ParticleSystemBakeTextureOptions options);
```

## Declaration

```csharp
public int BakeTrailsTexture(ref Texture2D verticesTexture,
ref Texture2D indicesTexture,
Camera camera,
ParticleSystemBakeTextureOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| verticesTexture | A Texture2D to receive the snapshot of the particle trail vertices. |
| indicesTexture | A Texture2D to receive the snapshot of the particle trail indices. |
| camera | The Camera used to determine which way camera-space particles face. |
| options | Specifies whether to include the rotation and scale of the Transform in the baked Texture2D. |

### Returns

**int**
The number of indices used by the Particle System trails.

### Description

Creates a snapshot of ParticleSystem Trails and stores them in a `Texture2D`.
