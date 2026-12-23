---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRenderer.BakeMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRenderer.BakeMesh.html"
source_sha256: 6792bcb668355916ee6b27281bdb629a37743bf7e61a0f16ff5826a355e7442f
---

# [ParticleSystemRenderer](ParticleSystemRenderer.md).BakeMesh

## Declaration

```csharp
public void BakeMesh(Mesh mesh,
ParticleSystemBakeMeshOptions options);
```

## Declaration

```csharp
public void BakeMesh(Mesh mesh,
Camera camera,
ParticleSystemBakeMeshOptions options);
```

## Declaration

```csharp
Obsolete 


public void BakeMesh(Mesh mesh,
bool useTransform);
```

## Declaration

```csharp
Obsolete 


public void BakeMesh(Mesh mesh,
Camera camera,
bool useTransform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mesh | A static Mesh to receive the snapshot of the particles. |
| camera | The Camera used to determine which way camera-space particles face. |
| options | Specifies whether to include the rotation and scale of the Transform in the baked Mesh. |
| useTransform | Specifies whether to include the rotation and scale of the Transform in the baked Mesh. |

### Description

Creates a snapshot of ParticleSystemRenderer and stores it in a `mesh`.
