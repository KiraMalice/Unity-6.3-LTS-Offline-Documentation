---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WSA.Tile.DeleteSecondary.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WSA.Tile.DeleteSecondary.html"
source_sha256: f43ae086633ed96651ef9b6c28522a3a55e044dd9a24cd792b8d91e3dcd71afb
---

# [Tile](WSA.Tile.md).DeleteSecondary

## Declaration

```csharp
public static void DeleteSecondary(string tileId);
```

## Declaration

```csharp
public static void DeleteSecondary(string tileId,
Vector2 pos);
```

## Declaration

```csharp
public static void DeleteSecondary(string tileId,
Rect area);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tileId | An identifier for secondary tile. |
| pos | The coordinates for a request to unpin tile. |
| area | The area on the screen above which the request to unpin tile will be displayed. |

### Description

Show a request to unpin secondary tile from start screen.
