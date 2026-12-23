---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorUpdateMode.Normal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorUpdateMode.Normal.html"
source_sha256: f21c98ce2fa5b99631c51d2420fcaa2443fb2f61b7f7f3256a6d88b5352fe5c4
---

# [AnimatorUpdateMode](AnimatorUpdateMode.md).Normal

## Declaration

```csharp

```

### Description

Animator updates in the Update loop, aligning with the main game loop for standard animation processing.

The Normal mode is suited for most general animations that are not critically dependent on precise timing with physics. It processes animations during the regular Update phase, which is synchronized with the rendering of frames, ensuring animations are updated at the frame rate of the game, providing consistent visual results.
