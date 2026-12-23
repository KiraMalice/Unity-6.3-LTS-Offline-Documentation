---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.KeyboardNavigationManipulator-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.KeyboardNavigationManipulator-ctor.html"
source_sha256: d4e6bbe2afb75b57bd8d097c0bc28bdabb5d796d197add77e0c2f0b3da5a0381
---

# KeyboardNavigationManipulator Constructor

## Declaration

```csharp
public KeyboardNavigationManipulator(Action<KeyboardNavigationOperation,EventBase> action);
```

### Parameters

| Parameter | Description |
| --- | --- |
| action | This action is invoked when specific low level events are dispatched to the target [VisualElement](UIElements.VisualElement.md), with a specific value of [KeyboardNavigationOperation](UIElements.KeyboardNavigationOperation.md) and a reference to the original low level event. |

### Description

Initializes and returns an instance of KeyboardNavigationManipulator, configured to invoke the specified callback.
