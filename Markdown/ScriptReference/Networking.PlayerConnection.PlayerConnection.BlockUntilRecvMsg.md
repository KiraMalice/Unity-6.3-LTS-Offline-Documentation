---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.PlayerConnection.PlayerConnection.BlockUntilRecvMsg.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.PlayerConnection.PlayerConnection.BlockUntilRecvMsg.html"
source_sha256: ab69946a575072c616fe05db85654d446bb0c6761bc9e69ccb0c8ec18cb30090
---

# [PlayerConnection](Networking.PlayerConnection.PlayerConnection.md).BlockUntilRecvMsg

## Declaration

```csharp
public bool BlockUntilRecvMsg(Guid messageId,
int timeout);
```

### Parameters

| Parameter | Description |
| --- | --- |
| messageId | The type ID of the message that is sent to the Editor. |
| timeout | The time-out specified in milliseconds. |

### Returns

**bool**
Returns true when the message is received and false if the call timed out.

### Description

Blocks the calling thread until either a message with the specified `messageId` is received or the specified time-out elapses.
