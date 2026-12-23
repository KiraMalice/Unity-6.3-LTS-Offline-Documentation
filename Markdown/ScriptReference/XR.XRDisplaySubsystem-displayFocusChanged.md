---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem-displayFocusChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem-displayFocusChanged.html"
source_sha256: 473eb0e3b3846c2ae6716082ec1eed690c38ee50c32fdcad20b4d33ad0534606
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).displayFocusChanged

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Delegate method to call when the event is sent. |

### Description

Event sent when XR display focus changes.

This event is sent on the main thread.

```csharp
using UnityEngine;
using UnityEngine.XR;

public class ExampleClass : MonoBehaviour
{
    public XRDisplaySubsystem display;

    void OnEnable()
    {
        display.displayFocusChanged += HandleFocusChanged;
    }

    void OnDisable()
    {
        display.displayFocusChanged -= HandleFocusChanged;
    }

    void HandleFocusChanged(bool focus)
    {
    }
}
```
