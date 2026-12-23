---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorState-timeParameter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorState-timeParameter.html"
source_sha256: f2c8b4e97b91006d2077bc328cb790bd24857a540f44688effb43f8dad53c44a
---

# [AnimatorState](Animations.AnimatorState.md).timeParameter

## Declaration

```csharp
public string timeParameter;
```

### Description

If timeParameterActive is true, the value of this Parameter will be used instead of normalized time.

Parametrized Time and Root motion are not compatible. Root motion relies on previous and current time to compute a delta displacement. When you activate parametrized time, root motion is not computed anymore when this state is playing.
