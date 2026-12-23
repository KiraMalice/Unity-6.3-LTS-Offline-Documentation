---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.PlayerConnection.PlayerConnection.RegisterDisconnection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.PlayerConnection.PlayerConnection.RegisterDisconnection.html"
source_sha256: 545e4610c470367e65cd594dbacd5a14fd93575338b907319fba4114a1ceefc8
---

# [PlayerConnection](Networking.PlayerConnection.PlayerConnection.md).RegisterDisconnection

## Declaration

```csharp
public void RegisterDisconnection(UnityAction<int> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | The Action that is called when a Player disconnects from the Editor. |

### Description

Registers a callback to be called when Editor disconnects.
