---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input.GetLastPenContactEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input.GetLastPenContactEvent.html"
source_sha256: d91bdea7977c57b2b43e0d79b4761632ca42fe1598bf194235783eab920fd9d2
---

# [Input](Input.md).GetLastPenContactEvent

## Declaration

```csharp
public static PenData GetLastPenContactEvent();
```

### Returns

**PenData**
Pen event details in the struct.

### Description

Returns the [PenData](PenData.md) for the last stored pen up or down event.

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
PenData.type will be set to PenEventType.Ignore if the event has already been processed by UIToolKit. GetPenEvent should be used to retrieve previous pen events.
