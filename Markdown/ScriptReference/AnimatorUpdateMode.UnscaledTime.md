---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorUpdateMode.UnscaledTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorUpdateMode.UnscaledTime.html"
source_sha256: 84b819d83f3c1f052d84e2696aea21851b2101d98e929ae3c1ef570894bb4389
---

# [AnimatorUpdateMode](AnimatorUpdateMode.md).UnscaledTime

## Declaration

```csharp

```

### Description

Animator updates independently of Time.timeScale, maintaining real-time animation progression.

This mode is beneficial when animations should continue unaffected by global time scale adjustments, such as when animating UI elements or background effects when the game is paused or slowed down. It guarantees consistent playback speed irrespective of time scale changes, enhancing player experience during time manipulation scenarios.
