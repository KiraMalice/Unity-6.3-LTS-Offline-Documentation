---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TrailRenderer.BakeMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TrailRenderer.BakeMesh.html"
source_sha256: 9b2d4466aaac43628de512a16f842b27d62caa19ee6e9094e6cfdff93d6fa8b1
---

# [TrailRenderer](TrailRenderer.md).BakeMesh

[Switch to Manual](../Manual/class-TrailRenderer.md "Go to TrailRenderer Component in the Manual")

## Declaration

```csharp
public void BakeMesh(Mesh mesh,
bool useTransform);
```

## Declaration

```csharp
public void BakeMesh(Mesh mesh,
Camera camera,
bool useTransform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mesh | A static mesh that will receive the snapshot of the trail. |
| camera | The camera used for determining which way camera-space trails will face. |
| useTransform | Include the rotation and scale of the Transform in the baked mesh. |

### Description

Creates a snapshot of TrailRenderer and stores it in `mesh`.
