---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PointerEventBase_1-pointerId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PointerEventBase_1-pointerId.html"
source_sha256: 252d124ac6d2b047922d2ed32bca277251c3a52cef201a9e705770a3569959d5
---

# [PointerEventBase<T0>](UIElements.PointerEventBase_1.md).pointerId

## Declaration

```csharp
public int pointerId;
```

### Description

Gets the identifier of the pointer that sent the event.

If the mouse sends the event, the identifier is set to 0. If a touchscreen device sends the event, the identifier
is set to the finger ID, which ranges from 1 to the number of touches the device supports.
