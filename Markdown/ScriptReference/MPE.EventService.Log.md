---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.EventService.Log.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.EventService.Log.html"
source_sha256: 29092b67f7ebb1230f5a84bb1678300746e442c8de580877207829166aacf72e
---

# [EventService](MPE.EventService.md).Log

## Declaration

```csharp
public static void Log(string msg);
```

## Declaration

```csharp
public static void Log(string msg,
LogType logType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| msg | The message to send. |
| logType | The type of the message (i.e. Info, Warning or Error). |

### Description

Sends a log message to the [ChannelService](MPE.ChannelService.md). Log messages are printed to the Console window.
