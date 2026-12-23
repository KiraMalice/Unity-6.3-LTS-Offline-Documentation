---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.EventDispatcherGate.Dispose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.EventDispatcherGate.Dispose.html"
source_sha256: 394c8c578b6cc4ef8041da13522b68dd6b1ca13c4a6ddde3514a9474d79a57d8
---

# [EventDispatcherGate](UIElements.EventDispatcherGate.md).Dispose

## Declaration

```csharp
public void Dispose();
```

### Description

Implementation of IDisposable.Dispose. Opens the gate. If all gates are open, events in the queue are processed.
