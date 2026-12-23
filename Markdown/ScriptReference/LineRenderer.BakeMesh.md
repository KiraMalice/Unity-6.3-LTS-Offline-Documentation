---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LineRenderer.BakeMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LineRenderer.BakeMesh.html"
source_sha256: 63a5403fa4af243e0f98877ee6ef760695fc15b7eb8a93d2de27f787558ccf28
---

# [LineRenderer](LineRenderer.md).BakeMesh

[Switch to Manual](../Manual/class-LineRenderer.md "Go to LineRenderer Component in the Manual")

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
| mesh | A static mesh that will receive the snapshot of the line. |
| camera | The camera used for determining which way camera-space lines will face. |
| useTransform | Include the rotation and scale of the Transform in the baked mesh. |

### Description

Creates a snapshot of LineRenderer and stores it in `mesh`.
