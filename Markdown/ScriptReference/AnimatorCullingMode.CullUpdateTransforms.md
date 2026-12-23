---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorCullingMode.CullUpdateTransforms.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorCullingMode.CullUpdateTransforms.html"
source_sha256: 69390cec2113e5efe98b56ef97895b22720a41ebc1b02ce4881a23077b86a22a
---

# [AnimatorCullingMode](AnimatorCullingMode.md).CullUpdateTransforms

## Declaration

```csharp

```

### Description

Retarget, IK and write of Transforms are disabled when renderers are not visible.

The statemachine and root motion will always be evaluated. Thus you will always receive the OnAnimatorMove callbacks.
All other animation will be skipped if the character is not visible.
Specifically evaluation of bone animation, IK, OnAnimatorIK will be skipped.  
  
Note that animation will still be visible in the Scene view, ie it is not affected by animation culling.
