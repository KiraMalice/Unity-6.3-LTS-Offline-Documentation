---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchFilterSettings-motionMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchFilterSettings-motionMode.html"
source_sha256: ba776e5f587d9161bf1b11da12fcfda4d0e035703248fa5720c122f14446bc0d
---

# [BatchFilterSettings](Rendering.BatchFilterSettings.md).motionMode

## Declaration

```csharp
public MotionVectorGenerationMode motionMode;
```

### Description

Specifies how to generate motion vectors in this draw range.

This corresponds to [Renderer.motionVectorGenerationMode](Renderer-motionVectorGenerationMode.md).

- If you set this to [MotionVectorGenerationMode.Camera](MotionVectorGenerationMode.Camera.md), Unity doesn't render the draw commands in per-object motion vector passes, regardless of each draw command's [BatchDrawCommand.flags](Rendering.BatchDrawCommand-flags.md).
- If you set this to [MotionVectorGenerationMode.Object](MotionVectorGenerationMode.Object.md), Unity renders the draw commands in per-object motion vector passes if the draw command has [BatchDrawCommandFlags.HasMotion](Rendering.BatchDrawCommandFlags.HasMotion.md) set.
- If you set this to [MotionVectorGenerationMode.ForceNoMotion](MotionVectorGenerationMode.ForceNoMotion.md), Unity renders the draw commands in per-object motion vector passes if the draw command has [BatchDrawCommandFlags.HasMotion](Rendering.BatchDrawCommandFlags.HasMotion.md) set, and it should output a zero motion vector. This behavior relies on the used shader being implemented correctly.
