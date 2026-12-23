---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BindingExtensions.TrackPropertyValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BindingExtensions.TrackPropertyValue.html"
source_sha256: 58777358b1c47d60bc79660ecc15cd2b64153a3847a4758403c8d726183d823a
---

# [BindingExtensions](UIElements.BindingExtensions.md).TrackPropertyValue

## Declaration

```csharp
public static void TrackPropertyValue(UIElements.VisualElement element,
SerializedProperty property,
Action<SerializedProperty> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| element | VisualElement tracking a property. |
| property | The SerializedProperty to track. |
| callback | Invoked when the tracked SerializedProperty value changes. |

### Description

Executes the callback when the property value changes. Unity checks properties for changes at regular intervals during the update loop.
If no callback is specified, a SerializedPropertyChangeEvent is sent to the target element.
