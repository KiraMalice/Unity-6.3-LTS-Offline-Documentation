---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.EventService.Request.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.EventService.Request.html"
source_sha256: 580f377c4a007f40296c421f7970f1d3e5d64ef26ab336fdc576d10878e9ec25
---

# [EventService](MPE.EventService.md).Request

## Declaration

```csharp
public static void Request(string eventType,
Action<Exception,object[]> promiseHandler,
object args,
long timeoutInMs,
MPE.EventDataSerialization eventDataSerialization);
```

## Declaration

```csharp
public static void Request(string eventType,
Action<Exception,object[]> promiseHandler,
object[] args,
long timeoutInMs,
MPE.EventDataSerialization eventDataSerialization);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventType | The request's event type name. |
| promiseHandler | The handler called when the Request is either fulfilled or cancelled, or times out. |
| args | Arguments sent with the request event. |
| timeoutInMs | The timeout value in milliseconds. After this amount of time passes the Request is considered to be cancelled. |
| eventDataSerialization | Specifies how to serialize the request's arguments. This can be standard JSON, or JSON annotated with JsonUtility. You can use the latter to convert the argument to a concrete Unity object that supports [JsonUtility.FromJson](JsonUtility.FromJson.md). |

### Description

Sends a request to all connected clients on the "events" channel.

Any client can attempt fulfill the request but only the first client that acknowledges the request can actually fulfill it.
