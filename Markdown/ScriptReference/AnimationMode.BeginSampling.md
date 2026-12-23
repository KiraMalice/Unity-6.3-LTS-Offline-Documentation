---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationMode.BeginSampling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationMode.BeginSampling.html"
source_sha256: 4436c1a1d3d9dfdc31a3479f05864f2882fa1f023c1e6b7d771bd75fcd8dd7e3
---

# [AnimationMode](AnimationMode.md).BeginSampling

## Declaration

```csharp
public static void BeginSampling();
```

### Description

Initialise the start of the animation clip sampling.

[BeginSampling](AnimationMode.BeginSampling.md) arranges for the ::SampleAnimationClip to
operate correctly. Not calling [BeginSampling](AnimationMode.BeginSampling.md) prevents the animation
data to be sampled. This function must be called immediately before the
[SampleAnimationClip](AnimationMode.SampleAnimationClip.md) is called. See the script example on the [AnimationMode](AnimationMode.md)
page to see this behaviour.
