---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationClip-localBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationClip-localBounds.html"
source_sha256: 60ce9a3a168f43b88712e0b4aabcffbcba7dcafbf8f4a8ac1c469b8d5dd1cea4
---

# [AnimationClip](AnimationClip.md).localBounds

[Switch to Manual](../Manual/class-AnimationClip.md "Go to AnimationClip Component in the Manual")

## Declaration

```csharp
public Bounds localBounds;
```

### Description

AABB of this Animation Clip in local space of Animation component that it is attached too.

It is precomputed on import for imported models/animations based on the meshes that this animation clip affects.
This bounding box is specific to the mesh(es) that this clip is attached to during import, i.e. this means
that it is calculated based on the file that is part of and on the "Model" file if you're using
Model@Animation notation.
