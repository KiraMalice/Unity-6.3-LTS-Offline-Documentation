---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRenderer.BakeTrailsMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRenderer.BakeTrailsMesh.html"
source_sha256: 83bc10810c781c47235b6a22c8e335f3e233388371e4a27fd9bd25a221456f01
---

# [ParticleSystemRenderer](ParticleSystemRenderer.md).BakeTrailsMesh

## Declaration

```csharp
public void BakeTrailsMesh(Mesh mesh,
ParticleSystemBakeMeshOptions options);
```

## Declaration

```csharp
public void BakeTrailsMesh(Mesh mesh,
Camera camera,
ParticleSystemBakeMeshOptions options);
```

## Declaration

```csharp
Obsolete 


public void BakeTrailsMesh(Mesh mesh,
bool useTransform);
```

## Declaration

```csharp
Obsolete 


public void BakeTrailsMesh(Mesh mesh,
Camera camera,
bool useTransform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mesh | A static Mesh to receive the snapshot of the particle trails. |
| camera | The Camera used to determine which way camera-space trails face. |
| options | Specifies whether to include the rotation and scale of the Transform in the baked Mesh. |
| useTransform | Specifies whether to include the rotation and scale of the Transform in the baked Mesh. |

### Description

Creates a snapshot of ParticleSystem Trails and stores them in a `mesh`.
