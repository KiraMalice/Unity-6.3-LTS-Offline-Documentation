---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PointerCaptureHelper.HasPointerCapture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PointerCaptureHelper.HasPointerCapture.html"
source_sha256: d4fe811fafe1dec3c7b55aeed4283f4498035574214b3db26b1195b519869fec
---

# [PointerCaptureHelper](UIElements.PointerCaptureHelper.md).HasPointerCapture

## Declaration

```csharp
public static bool HasPointerCapture(UIElements.IEventHandler handler,
int pointerId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handler | The VisualElement being tested. |
| pointerId | The captured pointer. |

### Returns

**bool**
True if element captured the pointer.

### Description

Tests whether the element has captured the pointer.
