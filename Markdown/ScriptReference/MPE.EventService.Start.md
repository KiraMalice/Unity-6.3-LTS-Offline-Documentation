---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.EventService.Start.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.EventService.Start.html"
source_sha256: 547d018bfb4b57f1dc1dce95c494d91b0111eb75f7be5c06f375ea64278f6032
---

# [EventService](MPE.EventService.md).Start

## Declaration

```csharp
public static void Start();
```

### Description

Starts the EventService so it listens to new messages.

Normally, Start is called automatically when a member of the EventService is invoked. However, you may sometimes need to call it explicitly. For example, if you called [EventService.Close](MPE.EventService.Close.md) you can use Start to restart the EventService.
