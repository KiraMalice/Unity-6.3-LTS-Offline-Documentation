---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.PlayerConnection.EditorConnection.Register.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.PlayerConnection.EditorConnection.Register.html"
source_sha256: 3f9330634b7fffcb3491d1e2dbac482f8d43e925378aa97441bfb73438071007
---

# [EditorConnection](Networking.PlayerConnection.EditorConnection.md).Register

## Declaration

```csharp
public void Register(Guid messageId,
UnityAction<MessageEventArgs> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| messageId | The message ID that invokes the callback when received by the Editor. |
| callback | Action that is executed when a message with ID `messageId` is received by the Editor. The callback includes the data that is sent from the Player, and the Player's ID. The Player ID is used to distinguish between multiple Players connected to the same Editor. |

### Description

Registers a callback on a certain message ID.

The message ID must be the same as that used in the PlayerConnection.Send().  
  
There can be multiple registered callbacks for one message ID, and these can be deregistered individually with [EditorConnection.Unregister](Networking.PlayerConnection.EditorConnection.Unregister.md).
