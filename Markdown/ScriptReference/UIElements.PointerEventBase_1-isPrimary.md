---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PointerEventBase_1-isPrimary.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PointerEventBase_1-isPrimary.html"
source_sha256: 2a407ea0ec0cbf73ff7079e17644ad7093339fa2e6ec800eb1544932e4efa52e
---

# [PointerEventBase<T0>](UIElements.PointerEventBase_1.md).isPrimary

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
