---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationState.RemoveMixingTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationState.RemoveMixingTransform.html"
source_sha256: cd20743af0e0402aecf66c006bc5ae610005bafaaa77a444ac942132d2731537
---

# [AnimationState](AnimationState.md).RemoveMixingTransform

## Declaration

```csharp
public void RemoveMixingTransform(Transform mix);
```

### Description

Removes a transform which should be animated.

You can only pass transforms that have been added through [AddMixingTransform](AnimationState.AddMixingTransform.md) function. If transform has been
added as `recursive`, then it will be removed as `recursive`. Once you remove all mixing transforms added to
animation state all curves become animated again.
Additional resources: [AddMixingTransform](AnimationState.AddMixingTransform.md) function.
