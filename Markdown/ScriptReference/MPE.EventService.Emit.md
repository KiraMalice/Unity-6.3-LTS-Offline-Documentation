---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.EventService.Emit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.EventService.Emit.html"
source_sha256: 7af1ed77bb149f82fb5c2573ebfd64887333c9fc13cdd597c720f35f6364f9b9
---

# [EventService](MPE.EventService.md).Emit

## Declaration

```csharp
public static void Emit(string eventType,
object args,
int targetId,
MPE.EventDataSerialization eventDataSerialization);
```

## Declaration

```csharp
public static void Emit(string eventType,
object[] args,
int targetId,
MPE.EventDataSerialization eventDataSerialization);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventType | The message's type name. |
| args | The arguments sent with the message. |
| targetId | When you send the event to a specific connection, this is the connection ID. By default it is set to -1, which sends the message to all other EventServices. |
| eventDataSerialization | Specifies how to serialize the request's arguments. This can be standard JSON, or JSON annotated with JsonUtility. You can use the latter to convert the argument to a concrete Unity object that supports [JsonUtility.FromJson](JsonUtility.FromJson.md). |

### Description

Sends a fire-and-forget message to all [ChannelClient](MPE.ChannelClient.md)s connected to the "events" route.
