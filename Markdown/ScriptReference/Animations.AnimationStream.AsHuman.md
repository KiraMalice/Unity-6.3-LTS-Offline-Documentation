---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationStream.AsHuman.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationStream.AsHuman.html"
source_sha256: 249154e7ae6abb2993060a31d6c27cc70bd69f136c173af7f2e04bd22163f3cb
---

# [AnimationStream](Animations.AnimationStream.md).AsHuman

## Declaration

```csharp
public Animations.AnimationHumanStream AsHuman();
```

### Returns

**AnimationHumanStream**
Returns the same stream, but as an [AnimationHumanStream](Animations.AnimationHumanStream.md).

### Description

Gets the same stream, but as an [AnimationHumanStream](Animations.AnimationHumanStream.md).

This function throws an `InvalidOperationException` is the avatar is not a humanoid.  
  
Additional resources: [isHumanStream](Animations.AnimationStream-isHumanStream.md).
