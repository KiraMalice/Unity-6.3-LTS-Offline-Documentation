---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.PlayerConnection.PlayerConnection.Register.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.PlayerConnection.PlayerConnection.Register.html"
source_sha256: a063cb8c83b9fcf8dde04d6266837886db7577a944e9afaa1127b05e4d74d48a
---

# [PlayerConnection](Networking.PlayerConnection.PlayerConnection.md).Register

## Declaration

```csharp
public void Register(Guid messageId,
UnityAction<MessageEventArgs> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| messageId | The message ID that should cause the Action `callback` to be executed when received. |
| callback | Action that is executed when a message with ID `messageId` is received by the Editor. The callback includes the data that is sent from the Player, and the Player ID. The Player ID is always 1, because only one Editor can be connected. |

### Description

Registers a listener for a specific message ID, with an Action to be executed whenever that message is received by the Editor.
This ID must be the same as for messages sent from EditorConnection.Send().
