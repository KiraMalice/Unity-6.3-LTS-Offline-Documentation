---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelService.GetOrCreateChannel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelService.GetOrCreateChannel.html"
source_sha256: bdc2168fa5c57157cea08bb6755fe2eece0e7b50f6be4a2c399fafff84800718
---

# [ChannelService](MPE.ChannelService.md).GetOrCreateChannel

## Declaration

```csharp
public static Unity.Android.Gradle.Manifest.Action GetOrCreateChannel(string channelName,
Action<int,byte[]> handler);
```

### Parameters

| Parameter | Description |
| --- | --- |
| channelName | The name of the channel to retrieve. |
| handler | The channel handler to register. |

### Returns

**Action**
This action can be invoked to unregister the handler from the channel (see [ChannelService.UnregisterMessageHandler](MPE.ChannelService.UnregisterMessageHandler.md)).

### Description

Gets or creates a new channel.

When you create a channel, the ChannelService listens to connections on it, and routes all messages sent to it. You have to register a handler to process the messages and send them back to other clients."  
  
If a channel with the same name already exists, it appends the handler to its list of handlers. This allows you to log or listen to all messages sent to a specific channel.
