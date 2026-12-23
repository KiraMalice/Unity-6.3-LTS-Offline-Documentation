---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PointerCaptureHelper.GetCapturingElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PointerCaptureHelper.GetCapturingElement.html"
source_sha256: 025a46cd3bc00ad002960052f4f77752add1fcd4ad9ce5cd26f18b40e0b717e1
---

# [PointerCaptureHelper](UIElements.PointerCaptureHelper.md).GetCapturingElement

## Declaration

```csharp
public static UIElements.IEventHandler GetCapturingElement(UIElements.IPanel panel,
int pointerId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| panel | The panel that holds the element. |
| pointerId | The captured pointer. |

### Returns

**IEventHandler**
The element that is capturing the pointer.

### Description

Returns the element that is capturing the pointer.
