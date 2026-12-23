---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.EventBase-target.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.EventBase-target.html"
source_sha256: d884bbd6cbef7170a1559d433f7530f0fca2cfe2e6ba082c5997d120f2f4abf4
---

# [EventBase](UIElements.EventBase.md).target

## Declaration

```csharp
public UIElements.IEventHandler target;
```

### Description

The target visual element that received this event. Unlike currentTarget, this target does not change when
the event is sent to other elements along the propagation path.
