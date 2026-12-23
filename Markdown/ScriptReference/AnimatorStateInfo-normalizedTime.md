---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorStateInfo-normalizedTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorStateInfo-normalizedTime.html"
source_sha256: f8100be7898449718c0c36faa6f3b0140d5e16e11c164393fcb2e023a9225042
---

# [AnimatorStateInfo](AnimatorStateInfo.md).normalizedTime

## Declaration

```csharp
public float normalizedTime;
```

### Description

Normalized time of the State.

The normalized time is a progression ratio. The integer part is the number of times the State has looped. The fractional part is a percentage (0-1) that represents the progress of the current loop. For example, a normalized time of 2.5 means that the State has looped twice (2) and has progressed halfway (50% or .5) through its third loop.
