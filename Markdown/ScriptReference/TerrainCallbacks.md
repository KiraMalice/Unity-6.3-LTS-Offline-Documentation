---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainCallbacks.html"
source_sha256: 925b83638f466848f6c1f52cf707887965272301efe989bef37122b87c7cb6a7
---

# TerrainCallbacks

class in
UnityEngine

/

Implemented in:[UnityEngine.TerrainModule](UnityEngine.TerrainModule.md)

## Declaration

```csharp

```

### Description

This static class provides events that Unity triggers when Terrain data changes.

### Events

| Event | Description |
| --- | --- |
| [heightmapChanged](TerrainCallbacks-heightmapChanged.md) | This event is triggered after there are changes to Terrain height data. |
| [textureChanged](TerrainCallbacks-textureChanged.md) | This event is triggered after there are changes to Terrain textures. |

### Delegates

| Delegate | Description |
| --- | --- |
| [HeightmapChangedCallback](TerrainCallbacks.HeightmapChangedCallback.md) | Use this delegate type with heightmapChanged to monitor all changes to the Terrain heightmap. |
| [TextureChangedCallback](TerrainCallbacks.TextureChangedCallback.md) | Use this delegate type with textureChanged to monitor all the changes to Terrain textures. |
