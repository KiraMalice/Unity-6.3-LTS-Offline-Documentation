---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WSA.Tile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WSA.Tile.html"
source_sha256: 4682d2cab71c09fd9d599116a5bde4d63a4bd9a2ea18f3dff507418f81fc734d
---

# Tile

class in
UnityEngine.WSA

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents tile on Windows start screen

This class can be used to create or update secondary tiles on start screen and get instances of tiles to send notifications to them.

### Static Properties

| Property | Description |
| --- | --- |
| [main](WSA.Tile-main.md) | Returns applications main tile |

### Properties

| Property | Description |
| --- | --- |
| [exists](WSA.Tile-exists.md) | Whether secondary tile is pinned to start screen. |
| [hasUserConsent](WSA.Tile-hasUserConsent.md) | Whether secondary tile was approved (pinned to start screen) or rejected by user. |
| [id](WSA.Tile-id.md) | A unique string, identifying secondary tile |

### Public Methods

| Method | Description |
| --- | --- |
| [Delete](WSA.Tile.Delete.md) | Show a request to unpin secondary tile from start screen. |
| [PeriodicBadgeUpdate](WSA.Tile.PeriodicBadgeUpdate.md) | Starts periodic update of a badge on a tile. |
| [PeriodicUpdate](WSA.Tile.PeriodicUpdate.md) | Starts periodic update of a tile. |
| [RemoveBadge](WSA.Tile.RemoveBadge.md) | Remove badge from tile. |
| [StopPeriodicBadgeUpdate](WSA.Tile.StopPeriodicBadgeUpdate.md) | Stops previously started periodic update of a tile. |
| [StopPeriodicUpdate](WSA.Tile.StopPeriodicUpdate.md) | Stops previously started periodic update of a tile. |
| [Update](WSA.Tile.Update.md) | Send a notification for tile (update tiles look). |
| [UpdateBadgeImage](WSA.Tile.UpdateBadgeImage.md) | Sets or updates badge on a tile to an image. |
| [UpdateBadgeNumber](WSA.Tile.UpdateBadgeNumber.md) | Set or update a badge on a tile to a number. |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateOrUpdateSecondary](WSA.Tile.CreateOrUpdateSecondary.md) | Creates new or updates existing secondary tile. |
| [DeleteSecondary](WSA.Tile.DeleteSecondary.md) | Show a request to unpin secondary tile from start screen. |
| [Exists](WSA.Tile.Exists.md) | Whether secondary tile is pinned to start screen. |
| [GetSecondaries](WSA.Tile.GetSecondaries.md) | Gets all secondary tiles. |
| [GetSecondary](WSA.Tile.GetSecondary.md) | Returns the secondary tile, identified by tile id. |
| [GetTemplate](WSA.Tile.GetTemplate.md) | Get template XML for tile notification. |
