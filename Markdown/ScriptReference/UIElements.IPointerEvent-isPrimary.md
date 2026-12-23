---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IPointerEvent-isPrimary.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IPointerEvent-isPrimary.html"
source_sha256: 51a1a8482a6d4cc55c408f4a93d3163a3d3824bb487ada1756e0824d440b1aa9
---

# [IPointerEvent](UIElements.IPointerEvent.md).isPrimary

## Declaration

```csharp
public bool isPrimary;
```

### Description

Gets a boolean value that indicates whether the pointer is a primary pointer. True means the pointer is a primary
pointer. False means it isn't.

A primary pointer is a pointer that manipulates the mouse cursor. The mouse pointer is always a primary pointer. For touch
events, the first finger that touches the screen is the primary pointer. Once it is processed, a pointer event from a primary
pointer generates compatibility mouse events.
