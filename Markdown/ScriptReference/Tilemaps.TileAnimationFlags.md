---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.TileAnimationFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.TileAnimationFlags.html"
source_sha256: 6ddac178b79b66f7f645492d1dacc91d88b3f19c0f1456ce791982e45642209f
---

# TileAnimationFlags

enumeration

## Declaration

```csharp

```

### Description

Options for flags controlling behavior for a Tile Animation on a [Tilemap](Tilemaps.Tilemap.md).

### Properties

| Property | Description |
| --- | --- |
| [None](Tilemaps.TileAnimationFlags.None.md) | Sets no TileAnimationFlags and the Tile Animation will run normally. |
| [LoopOnce](Tilemaps.TileAnimationFlags.LoopOnce.md) | Loops the Tile Animation once, then stops on the last Sprite of the animation. |
| [PauseAnimation](Tilemaps.TileAnimationFlags.PauseAnimation.md) | Pauses the Tile Animation, stopping it from running. |
| [UpdatePhysics](Tilemaps.TileAnimationFlags.UpdatePhysics.md) | Updates the Physics Shape in the TilemapCollider2D whenever the Tile Animation switches to the next Sprite in the animation. |
| [UnscaledTime](Tilemaps.TileAnimationFlags.UnscaledTime.md) | When true, the unscaled time is used to run the Tile Animation. Otherwise, the scaled time is used to run the Tile Animation. |
| [SyncAnimation](Tilemaps.TileAnimationFlags.SyncAnimation.md) | When set, this will sync the start time of this Tile Animation with other Tile Animations that are the same. |
