---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PointerCaptureEventBase_1-relatedTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PointerCaptureEventBase_1-relatedTarget.html"
source_sha256: 50ebda8210fba118f44716a9a327db2a53ec9b04a8d2ba9ea1548141e615f01a
---

# [PointerCaptureEventBase<T0>](UIElements.PointerCaptureEventBase_1.md).relatedTarget

## Declaration

```csharp
public UIElements.IEventHandler relatedTarget;
```

### Description

For PointerCaptureEvent and MouseCaptureEvent, returns the VisualElement that loses the pointer capture, if any. For PointerCaptureOutEvent and MouseCaptureOutEvent, returns the VisualElement that captures the pointer.
