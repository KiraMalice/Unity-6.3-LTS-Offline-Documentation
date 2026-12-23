---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.PlayerConnection.IConnectionState-connectedToTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.PlayerConnection.IConnectionState-connectedToTarget.html"
source_sha256: 21e6d78f537e0fe4286435bec6ef701388f2e80f66f10694a227da4c04babf08
---

# [IConnectionState](Networking.PlayerConnection.IConnectionState.md).connectedToTarget

## Declaration

```csharp
public Networking.PlayerConnection.ConnectionTarget connectedToTarget;
```

### Description

Supplies the type of the established connection, as in whether the target is a Player or an Editor.

ConnectionTarget.None could only be true from within a Player, because the Editor will always fall back to a connection to itself if no other target is connected.
