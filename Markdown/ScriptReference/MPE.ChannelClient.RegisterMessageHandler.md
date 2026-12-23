---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelClient.RegisterMessageHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelClient.RegisterMessageHandler.html"
source_sha256: fe6bf29b1e69cb03037b8bed60f715c25ee7ed836ac780c9e2c68dd877d4453e
---

# [ChannelClient](MPE.ChannelClient.md).RegisterMessageHandler

## Declaration

```csharp
public Unity.Android.Gradle.Manifest.Action RegisterMessageHandler(Action<string> handler);
```

## Declaration

```csharp
public Unity.Android.Gradle.Manifest.Action RegisterMessageHandler(Action<byte[]> handler);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handler | A handler for all incoming messages on a specific channel. |

### Returns

**Action**
An action that, when invoked, unregisters the ChannelClient handler (See [ChannelClient.UnregisterMessageHandler](MPE.ChannelClient.UnregisterMessageHandler.md)).

### Description

Registers a new handler on a specific channel. The new handler is called whenever a message is sent to the [ChannelClient](MPE.ChannelClient.md).
