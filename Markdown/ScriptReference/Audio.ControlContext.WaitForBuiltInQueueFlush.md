---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ControlContext.WaitForBuiltInQueueFlush.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ControlContext.WaitForBuiltInQueueFlush.html"
source_sha256: d20ebfe070d33a9d5e6a91ed34a8927429dcdc047015b46624699eadf56a2a0f
---

# [ControlContext](Audio.ControlContext.md).WaitForBuiltInQueueFlush

## Declaration

```csharp
public static void WaitForBuiltInQueueFlush();
```

### Description

Forcefully wait for any commands created on builtIn or on any derivative
objects to have taken effect.

Normally this happens automatically over time. This should only be used in exceptional scenarios
(because it mostly likely stalls for a while) or for deterministic testing.
