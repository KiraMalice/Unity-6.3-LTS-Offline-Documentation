---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IPointerEvent-pointerId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IPointerEvent-pointerId.html"
source_sha256: a8993239bf4dad9c0893ba2d652016aee8fac0b9373f4ea84a2e7917eac1056c
---

# [IPointerEvent](UIElements.IPointerEvent.md).pointerId

## Declaration

```csharp
public int pointerId;
```

### Description

Gets the identifier of the pointer that sends the event.

If the mouse sends the event, the identifier is set to 0. If a touchscreen device sends the event, the identifier
is set to the finger ID, which ranges from 1 to the number of touches the device supports.
