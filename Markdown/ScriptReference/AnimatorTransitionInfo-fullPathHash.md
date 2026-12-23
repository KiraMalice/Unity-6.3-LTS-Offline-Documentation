---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorTransitionInfo-fullPathHash.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorTransitionInfo-fullPathHash.html"
source_sha256: d1d661b70b207f59727a4ed16f2cffd9d850cfc14d130c194e5934895c22af47
---

# [AnimatorTransitionInfo](AnimatorTransitionInfo.md).fullPathHash

## Declaration

```csharp
public int fullPathHash;
```

### Description

The hash name of the Transition.

Format is "FULLPATH.CURRENT\_STATE -> FULLPATH.NEXT\_STATE".  
  
The hash is generated using [Animator.StringToHash](Animator.StringToHash.md).
