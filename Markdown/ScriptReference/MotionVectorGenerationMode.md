---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MotionVectorGenerationMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MotionVectorGenerationMode.html"
source_sha256: e14a9fe440c7468588d4bfd5d27c2737c35d8147a5d3262e7e40c1d4e966d768
---

# MotionVectorGenerationMode

enumeration

## Declaration

```csharp

```

### Description

The type of motion vectors that should be generated.

Additional resources: [DepthTextureMode.MotionVectors](DepthTextureMode.MotionVectors.md), [SkinnedMeshRenderer.skinnedMotionVectors](SkinnedMeshRenderer-skinnedMotionVectors.md), [PassType.MotionVectors](Rendering.PassType.MotionVectors.md), [SystemInfo.supportsMotionVectors](SystemInfo-supportsMotionVectors.md).

### Properties

| Property | Description |
| --- | --- |
| [Camera](MotionVectorGenerationMode.Camera.md) | Use only camera movement to track motion. |
| [Object](MotionVectorGenerationMode.Object.md) | Use a specific pass (if required) to track motion. |
| [ForceNoMotion](MotionVectorGenerationMode.ForceNoMotion.md) | Do not track motion. Motion vectors will be 0. |
