---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.PlayerConnection.PlayerConnection.Unregister.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.PlayerConnection.PlayerConnection.Unregister.html"
source_sha256: e312d7dc4f328c58371741a15381990c7cc07097f04a6c36f391b2bc82e51354
---

# [PlayerConnection](Networking.PlayerConnection.PlayerConnection.md).Unregister

## Declaration

```csharp
public void Unregister(Guid messageId,
UnityAction<MessageEventArgs> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| messageId | Message ID associated with the callback that you wish to deregister. |
| callback | The associated callback function you wish to deregister. |

### Description

Deregisters a message listener.

Only deregisters the callback that is matched with the message ID and callback. Other registered callbacks with the same message ID are unaffected.
