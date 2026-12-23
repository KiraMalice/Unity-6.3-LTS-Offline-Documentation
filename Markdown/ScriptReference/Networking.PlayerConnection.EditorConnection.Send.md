---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.PlayerConnection.EditorConnection.Send.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.PlayerConnection.EditorConnection.Send.html"
source_sha256: f789178a68525942d3951a745a78d2ba6cfb6a2696e19a59c9d0f776f6b4a289
---

# [EditorConnection](Networking.PlayerConnection.EditorConnection.md).Send

## Declaration

```csharp
public void Send(Guid messageId,
byte[] data,
int playerId);
```

## Declaration

```csharp
public void Send(Guid messageId,
byte[] data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| messageId | The type ID of the message to send to the connected Players. |
| playerId | The ID of the Player that you want to sent this message to. If you want to send it to all Players, set this to 0. |

### Description

Sends data to the connected Players.
