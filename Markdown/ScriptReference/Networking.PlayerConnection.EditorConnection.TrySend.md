---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.PlayerConnection.EditorConnection.TrySend.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.PlayerConnection.EditorConnection.TrySend.html"
source_sha256: 505c330cc67966ca4768b4c4c7691256c8a5455f9226a5a3c1c576e14415b0e0
---

# [EditorConnection](Networking.PlayerConnection.EditorConnection.md).TrySend

## Declaration

```csharp
public bool TrySend(Guid messageId,
byte[] data,
int playerId);
```

## Declaration

```csharp
public bool TrySend(Guid messageId,
byte[] data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| messageId | The type ID of the message to send to the connected Players. |
| playerId | The ID of the Player that you want to sent this message to. If you want to send it to all Players, set this to 0.. |

### Returns

**bool**
Returns true when the Editor sends data successfully, and false when there is no space in the socket ring buffer or sending fails.

### Description

Attempts to send data from the Editor to the connected Players.
