---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animation-animateOnlyIfVisible.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animation-animateOnlyIfVisible.html"
source_sha256: 247db20c3267ef99b4a31f21ba000dbbc78134ee01f3a1a456872b6323ac8f8f
---

**Method group is Obsolete**

# [Animation](Animation.md).animateOnlyIfVisible

[Switch to Manual](../Manual/class-Animation.md "Go to Animation Component in the Manual")

## Declaration

```csharp
Obsolete 

public bool animateOnlyIfVisible;
```

### Description

When turned on, Unity might stop animating if it thinks that the results of the animation won't be visible to the user.

This could save you some performance if you have things animating outside of the viewport, whose animation is only important
when the user can actually see the thing that is being animated.
