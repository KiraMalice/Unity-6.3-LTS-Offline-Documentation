---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PointerCaptureEventBase_1-pointerId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PointerCaptureEventBase_1-pointerId.html"
source_sha256: 91cee9335be6f137dae23f46aaea0c647c9b7983c11840f2246fe72f3b627b24
---

# [PointerCaptureEventBase<T0>](UIElements.PointerCaptureEventBase_1.md).pointerId

## Declaration

```csharp
public int pointerId;
```

### Description

Identifies the pointer that sends the event.

If the mouse sends the event, this property is set to 0. If a touchscreen device sends the event, this property is set to the finger ID, which ranges from 1 to the number of touches the device supports.
