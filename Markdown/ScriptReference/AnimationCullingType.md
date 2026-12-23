---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationCullingType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationCullingType.html"
source_sha256: a56424c6c1fdd12fac27c58ca747ce9f481ce764d656be1e13f39ffb4ae600cf
---

# AnimationCullingType

enumeration

## Declaration

```csharp

```

### Description

This enum controlls culling of Animation component.

When culling is enabled, Unity might stop animating if it thinks that the results of the animation won't be visible to the user.
This could save you some performance if you have things animating outside of the viewport, whose animation is only important
when the user can actually see the thing that is being animated. When Animation component is culled it
won't do anything: it won't update animation states, execute events or sample animations.

### Properties

| Property | Description |
| --- | --- |
| [AlwaysAnimate](AnimationCullingType.AlwaysAnimate.md) | Animation culling is disabled - object is animated even when offscreen. |
| [BasedOnRenderers](AnimationCullingType.BasedOnRenderers.md) | Animation is disabled when renderers are not visible. |
