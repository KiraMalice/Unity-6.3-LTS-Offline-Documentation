---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelClientScope-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelClientScope-ctor.html"
source_sha256: 4f0180be02a7951b3cf549646b8cf637462f1158dd35c3ea20b810b5402db148
---

# ChannelClientScope Constructor

## Declaration

```csharp
public ChannelClientScope(bool autoTick,
string channelName,
Action<string> handler,
bool closeClientOnExit);
```

## Declaration

```csharp
public ChannelClientScope(bool autoTick,
string channelName,
Action<byte[]> handler,
bool closeClientOnExit);
```

### Parameters

| Parameter | Description |
| --- | --- |
| autoTick | If true, starts the channel client in auto tick mode. |
| channelName | Name of the channel to open. |
| handler | Handler to process message on the channel. |
| closeClientOnExit | If true, closes the client on exit. |

### Description

Create a new Channel Client scope.
