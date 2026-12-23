---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BindingExtensions.TrackSerializedObjectValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BindingExtensions.TrackSerializedObjectValue.html"
source_sha256: cb7c92715a4d23bca72d71c22e93b644daa84a9aba1609af22f23b950f7178bb
---

# [BindingExtensions](UIElements.BindingExtensions.md).TrackSerializedObjectValue

## Declaration

```csharp
public static void TrackSerializedObjectValue(UIElements.VisualElement element,
SerializedObject obj,
Action<SerializedObject> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| element | VisualElement tracking an object. |
| obj | The SerializedObject to track. |
| callback | Invoked when one of the tracked SerializedObject's value changes. |

### Description

Executes the callback when the property value changes. Unity checks properties for changes at regular intervals during the update loop.
If no callback is specified, a SerializedPropertyChangeEvent is sent to the target element.
