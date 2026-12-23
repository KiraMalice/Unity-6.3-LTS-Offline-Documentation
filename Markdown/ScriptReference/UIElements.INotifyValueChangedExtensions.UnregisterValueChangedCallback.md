---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.INotifyValueChangedExtensions.UnregisterValueChangedCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.INotifyValueChangedExtensions.UnregisterValueChangedCallback.html"
source_sha256: fadd2eacf32dec0552855c663d3b11880db69ae16e3c07ff8d3760c9bf056b4b
---

# [INotifyValueChangedExtensions](UIElements.INotifyValueChangedExtensions.md).UnregisterValueChangedCallback

## Declaration

```csharp
public static bool UnregisterValueChangedCallback(INotifyValueChanged<T> control,
EventCallback<ChangeEvent<T>> callback);
```

### Description

Unregisters this callback from receiving ChangeEvent\_1 when the value is changed.
