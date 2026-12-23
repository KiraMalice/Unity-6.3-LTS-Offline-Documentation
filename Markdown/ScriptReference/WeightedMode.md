---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WeightedMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WeightedMode.html"
source_sha256: f5481f4c820ed5c4def97459925152eebb61ae634678f0f5aee9ecaa2b7a00a6
---

# WeightedMode

enumeration

## Declaration

```csharp

```

### Description

Sets which weights to use when calculating curve segments.

Additional resources: [Keyframe.weightedMode](Keyframe-weightedMode.md), [Keyframe.inWeight](Keyframe-inWeight.md), [Keyframe.outWeight](Keyframe-outWeight.md).

### Properties

| Property | Description |
| --- | --- |
| [None](WeightedMode.None.md) | Exclude both inWeight or outWeight when calculating curve segments. |
| [In](WeightedMode.In.md) | Include inWeight when calculating the previous curve segment. |
| [Out](WeightedMode.Out.md) | Include outWeight when calculating the next curve segment. |
| [Both](WeightedMode.Both.md) | Include inWeight and outWeight when calculating curve segments. |
