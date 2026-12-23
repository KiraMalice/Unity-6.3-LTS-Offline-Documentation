---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animation.Blend.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animation.Blend.html"
source_sha256: 84e37afc93648befbfa88cda13ef89451de9b32273ce988a9627c4f2110ecc4c
---

# [Animation](Animation.md).Blend

[Switch to Manual](../Manual/class-Animation.md "Go to Animation Component in the Manual")

## Declaration

```csharp
public void Blend(string animation,
float targetWeight = 1.0F,
float fadeLength = 0.3F);
```

### Description

Blends the animation named `animation` towards `targetWeight` over the next `time` seconds.

Playback of other animations will not be affected.
