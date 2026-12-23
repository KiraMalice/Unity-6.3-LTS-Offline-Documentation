---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.VisitContext_2.ContinueVisitationWithoutAdapters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.VisitContext_2.ContinueVisitationWithoutAdapters.html"
source_sha256: 524e8934657bd2d16d2a3a9b4ede37bb8a9a7a87b97181f0e15a5bcf13e706ef
---

# [VisitContext<T0,T1>](Unity.Properties.VisitContext_2.md).ContinueVisitationWithoutAdapters

## Declaration

```csharp
public void ContinueVisitationWithoutAdapters(ref TContainer container,
ref TValue value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container being visited. |
| value | The value being visited. |

### Description

Continues visitation while skipping the next visitation adapters.
