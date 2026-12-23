---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CullingGroupEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CullingGroupEvent.html"
source_sha256: ec9653313895d3c6b6a14d70beaf3cfb0df0100026afa284b72b95dff6011594
---

# CullingGroupEvent

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides information about the current and previous states of one sphere in a CullingGroup.

Additional resources: [CullingGroup.onStateChanged](CullingGroup-onStateChanged.md).

### Properties

| Property | Description |
| --- | --- |
| [currentDistance](CullingGroupEvent-currentDistance.md) | The current distance band index of the sphere, after the most recent culling pass. |
| [hasBecomeInvisible](CullingGroupEvent-hasBecomeInvisible.md) | Did this sphere change from being visible to being invisible in the most recent culling pass? |
| [hasBecomeVisible](CullingGroupEvent-hasBecomeVisible.md) | Did this sphere change from being invisible to being visible in the most recent culling pass? |
| [index](CullingGroupEvent-index.md) | The index of the sphere that has changed. |
| [isVisible](CullingGroupEvent-isVisible.md) | Was the sphere considered visible by the most recent culling pass? |
| [previousDistance](CullingGroupEvent-previousDistance.md) | The distance band index of the sphere before the most recent culling pass. |
| [wasVisible](CullingGroupEvent-wasVisible.md) | Was the sphere visible before the most recent culling pass? |
