---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.PlayerConnection.IConnectionState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.PlayerConnection.IConnectionState.html"
source_sha256: 6e68f253682ba37d8c2e8b164761521d18fd47cbc981c85f9299fabe88ffbebd
---

# IConnectionState

interface in
UnityEngine.Networking.PlayerConnection

## Declaration

```csharp

```

### Description

The state of an Editor-to-Player or Editor-to-Editor connection to be used in [PlayerConnectionGUI.ConnectionTargetSelectionDropdown](Networking.PlayerConnection.PlayerConnectionGUI.ConnectionTargetSelectionDropdown.md) or [PlayerConnectionGUILayout.ConnectionTargetSelectionDropdown](Networking.PlayerConnection.PlayerConnectionGUILayout.ConnectionTargetSelectionDropdown.md).

The interface inherits from IDisposable and all instances of it need to be disposed of before the reference to them is lost, for example by closing the window or during an assembly reload.
You can get an instance from Networking.PlayerConnection.PlayerConnectionGUIUtility.GetAttachToPlayerState.
For usage and code examples see: [PlayerConnectionGUI.ConnectionTargetSelectionDropdown](Networking.PlayerConnection.PlayerConnectionGUI.ConnectionTargetSelectionDropdown.md) or [PlayerConnectionGUILayout.ConnectionTargetSelectionDropdown](Networking.PlayerConnection.PlayerConnectionGUILayout.ConnectionTargetSelectionDropdown.md)

### Properties

| Property | Description |
| --- | --- |
| [connectedToTarget](Networking.PlayerConnection.IConnectionState-connectedToTarget.md) | Supplies the type of the established connection, as in whether the target is a Player or an Editor. |
| [connectionName](Networking.PlayerConnection.IConnectionState-connectionName.md) | The name of the connected target. |
