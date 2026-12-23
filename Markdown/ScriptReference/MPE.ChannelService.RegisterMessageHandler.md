---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelService.RegisterMessageHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelService.RegisterMessageHandler.html"
source_sha256: 19ad5f37c7472e93bcb0a4e8e262bbf5431c8af7eb6f357e0aa14e2022a1d46f
---

# [ChannelService](MPE.ChannelService.md).RegisterMessageHandler

## Declaration

```csharp
public static Unity.Android.Gradle.Manifest.Action RegisterMessageHandler(string channelName,
Action<int,byte[]> handler);
```

### Parameters

| Parameter | Description |
| --- | --- |
| channelName | The name of the channel. |
| handler | The handler that processes messages. |

### Returns

**Action**
An action that you can use to unregister the handler from message processing (see [ChannelService.UnregisterMessageHandler](MPE.ChannelService.UnregisterMessageHandler.md)).

### Description

Registers a handler to process all incoming messages on a specific channel.
