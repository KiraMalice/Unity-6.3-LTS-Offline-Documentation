---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationEvent-time.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationEvent-time.html"
source_sha256: ae176d549529173032de6f128d09b6c3603f400c5e39c64bcb6235f37cda1794
---

# [AnimationEvent](AnimationEvent.md).time

## Declaration

```csharp
public float time;
```

### Description

The time at which the event will be fired off.

The [AnimationEvent](AnimationEvent.md) obtains the clip length from its attached clip.
The time property determines when the event is processed. For example, if the clip length is
2s and `time` is set to 1.5f, then the function is called 1.5s after the animation
starts, and then every 2s. The example on the [AnimationEvent](AnimationEvent.md) page shows how to use the
`time` property.
