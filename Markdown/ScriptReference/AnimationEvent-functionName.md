---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationEvent-functionName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationEvent-functionName.html"
source_sha256: a8e4e27d7d3739534471a3416dfcd71be26be91eb6eacd3392ed9dc3b943c839
---

# [AnimationEvent](AnimationEvent.md).functionName

## Declaration

```csharp
public string functionName;
```

### Description

The name of the function that will be called.

This is the same as calling gameObject.SendMessage(animationEvent.functionName, animationEvent).
The function called can have zero or a single argument. See the script example at
[AnimationEvent](AnimationEvent.md) to see how `functionName` can be used.
