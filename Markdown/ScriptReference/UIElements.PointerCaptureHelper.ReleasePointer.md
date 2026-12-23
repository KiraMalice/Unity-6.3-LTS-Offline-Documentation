---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PointerCaptureHelper.ReleasePointer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PointerCaptureHelper.ReleasePointer.html"
source_sha256: 90ab0aefcfb6dc42fb16bc9ee10070f86aa759c3b1d0bb6e80ab54919a8c1e1b
---

# [PointerCaptureHelper](UIElements.PointerCaptureHelper.md).ReleasePointer

## Declaration

```csharp
public static void ReleasePointer(UIElements.IEventHandler handler,
int pointerId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handler | The element which potentially captured the pointer. |
| pointerId | The captured pointer. |

### Description

Tests whether an element captured a pointer and, if so, tells the element to release the pointer.

If a pointer release is requested during the propagation of an existing event, the release
takes effect only after the ongoing event has been fully dispatched and propagated.

---

## Declaration

```csharp
public static void ReleasePointer(UIElements.IPanel panel,
int pointerId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| panel | The panel that holds the element that captured the pointer. |
| pointerId | The captured pointer. |

### Description

Releases the pointer.

If a pointer release is requested during the propagation of an existing event, the release
takes effect only after the ongoing event has been fully dispatched and propagated.
