---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.PlayerConnection.ConnectionTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.PlayerConnection.ConnectionTarget.html"
source_sha256: cdf5986b609b667c6640f74d62d3865d928f533eae956c1899292ae5aa0812f6
---

# ConnectionTarget

enumeration

## Declaration

```csharp

```

### Description

The type of the connected target.

Used in [IConnectionState](Networking.PlayerConnection.IConnectionState.md). For example, this is used to signify whether the Editor is connected to a Player, or to an Editor. When the Editor is connected to another Editor or itself, it also picks up the PlayMode Player. If the Editor is not connected to a Player, it always falls back onto a connection to itself. Therefore, [ConnectionTarget.None](Networking.PlayerConnection.ConnectionTarget.None.md) is only applicable in a Player.

### Properties

| Property | Description |
| --- | --- |
| [None](Networking.PlayerConnection.ConnectionTarget.None.md) | No target is connected, this is only possible in a Player. |
| [Player](Networking.PlayerConnection.ConnectionTarget.Player.md) | The connected target is a Player. |
| [Editor](Networking.PlayerConnection.ConnectionTarget.Editor.md) | The connected target is an Editor. |
