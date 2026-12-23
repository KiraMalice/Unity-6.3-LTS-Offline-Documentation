---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRenderer.BakeTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRenderer.BakeTexture.html"
source_sha256: 59d6654f3988454c82beb44fd6f04a81d3cd118dd8e22a6f8554d2ad2b138497
---

# [ParticleSystemRenderer](ParticleSystemRenderer.md).BakeTexture

## Declaration

```csharp
public int BakeTexture(ref Texture2D verticesTexture,
ParticleSystemBakeTextureOptions options);
```

## Declaration

```csharp
public int BakeTexture(ref Texture2D verticesTexture,
Camera camera,
ParticleSystemBakeTextureOptions options);
```

## Declaration

```csharp
public int BakeTexture(ref Texture2D verticesTexture,
ref Texture2D indicesTexture,
ParticleSystemBakeTextureOptions options);
```

## Declaration

```csharp
public int BakeTexture(ref Texture2D verticesTexture,
ref Texture2D indicesTexture,
Camera camera,
ParticleSystemBakeTextureOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| verticesTexture | A Texture2D to receive the snapshot of the particle vertices. |
| indicesTexture | An optional Texture2D to receive the snapshot of the particle indices. |
| camera | The Camera used to determine which way camera-space particles face. |
| options | Specifies whether to include the rotation and scale of the Transform in the baked Texture2D. |

### Returns

**int**
The number of indices used by the Particle System.

### Description

Creates a snapshot of ParticleSystemRenderer and stores it in a `Texture2D`.
