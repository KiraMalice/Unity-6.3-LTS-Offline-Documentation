---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.EventDataSerialization.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.EventDataSerialization.html"
source_sha256: b58c31d738ce852196090698219481c13286a13c8e1a1f32c161239fbd8e5b4f
---

# EventDataSerialization

enumeration

## Declaration

```csharp

```

### Description

The Serialization type for sending a message, with arguments, using the [EventService](MPE.EventService.md). For more information about argument serialization, see [ChannelService.Broadcast](MPE.ChannelService.Broadcast.md) and ChannelService.Emit.

### Properties

| Property | Description |
| --- | --- |
| [StandardJson](MPE.EventDataSerialization.StandardJson.md) | Use normal JSON to send a message using the [[EventService]. The receiving handler gets JSON objects (Dictionary<string, object>, List<object>, primitive types) as arguments of his ChannelHandler. |
| [JsonUtility](MPE.EventDataSerialization.JsonUtility.md) | Use JsonUtility.ToJson to serialize a message argument. Additional metadata is added to the message to specify which type to convert the JSON to when it is received. |
